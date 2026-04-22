"""
Main Text-to-SQL Agent using Google Generative AI (Gemini)
"""

import os
import logging
from typing import Dict, Any, List, Optional
import json

import google.generativeai as genai
from database import DatabaseManager, SCHEMA_CONTEXT
from guardrails import input_validator, query_validator, rate_limiter
from prompts import get_system_prompt, get_analysis_prompt, SYSTEM_PROMPT

logger = logging.getLogger(__name__)


class ECommerceAgent:
    """Main agent for e-commerce Text-to-SQL queries"""
    
    def __init__(self, db_path: str = "./banco.db", api_key: Optional[str] = None):
        """
        Initialize the agent
        
        Args:
            db_path: Path to SQLite database
            api_key: Gemini API key (if None, reads from GOOGLE_API_KEY env var)
        """
        # Initialize database
        self.db_manager = DatabaseManager(db_path)
        self.db_path = db_path
        
        # Get allowed tables
        self.allowed_tables = self.db_manager.get_table_names()
        logger.info(f"Allowed tables: {self.allowed_tables}")
        
        # Initialize Gemini
        if api_key is None:
            api_key = os.getenv("GOOGLE_API_KEY")
        
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable not set")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-2.5-flash")
        logger.info("Gemini model initialized successfully")
    
    def query(self, question: str, user_id: str = "default") -> Dict[str, Any]:
        """
        Process a natural language question and return results
        
        Args:
            question: Natural language question
            user_id: User identifier for rate limiting
            
        Returns:
            Dictionary with query, results, and analysis
        """
        logger.info(f"Processing query: {question}")
        
        # Check rate limit
        if not rate_limiter.is_allowed(user_id):
            logger.warning(f"Rate limit exceeded for user {user_id}")
            return {
                "success": False,
                "error": "Rate limit exceeded. Please try again later.",
                "question": question
            }
        
        # Validate input
        valid, msg = input_validator.validate_user_question(question)
        if not valid:
            logger.error(f"Input validation failed: {msg}")
            return {
                "success": False,
                "error": msg,
                "question": question
            }
        
        # Generate SQL query
        try:
            sql_query = self._generate_sql(question)
            logger.info(f"Generated SQL: {sql_query}")
        except Exception as e:
            logger.error(f"Failed to generate SQL: {str(e)}")
            return {
                "success": False,
                "error": f"Failed to generate SQL query: {str(e)}",
                "question": question
            }
        
        # Validate generated query
        valid, msg = input_validator.validate_generated_query(sql_query, self.allowed_tables)
        if not valid:
            logger.error(f"Query validation failed: {msg}")
            return {
                "success": False,
                "error": f"Generated query failed safety checks: {msg}",
                "question": question,
                "query": sql_query
            }
        
        # Execute query
        try:
            results = self.db_manager.execute_query(sql_query)
            logger.info(f"Query executed successfully, returned {len(results)} rows")
        except Exception as e:
            logger.error(f"Query execution failed: {str(e)}")
            return {
                "success": False,
                "error": f"Query execution failed: {str(e)}",
                "question": question,
                "query": sql_query
            }
        
        # Generate analysis
        try:
            analysis = self._generate_analysis(question, results)
        except Exception as e:
            logger.warning(f"Analysis generation failed: {str(e)}")
            analysis = None
        
        return {
            "success": True,
            "question": question,
            "query": sql_query,
            "results": results,
            "row_count": len(results),
            "analysis": analysis
        }
    
    def _generate_sql(self, question: str) -> str:
        """
        Generate SQL query from natural language question
        
        Args:
            question: Natural language question
            
        Returns:
            SQL query string
        """
        prompt = f"""
{SYSTEM_PROMPT}

Convert this question to SQL:
{question}

Return ONLY the SQL query, nothing else.
"""
        
        response = self.model.generate_content(prompt)
        sql_query = response.text.strip()
        
        # Remove markdown code blocks if present
        if sql_query.startswith("```"):
            sql_query = sql_query.split("```")[1]
            if sql_query.startswith("sql"):
                sql_query = sql_query[3:]
        
        sql_query = sql_query.strip()
        
        return sql_query
    
    def _generate_analysis(self, question: str, results: List[Dict]) -> str:
        """
        Generate analysis of query results
        
        Args:
            question: Original question
            results: Query results
            
        Returns:
            Analysis text
        """
        if not results:
            return "No results found for this query."
        
        # Limit results for analysis
        sample_results = results[:10]
        results_text = json.dumps(sample_results, ensure_ascii=False, indent=2)
        
        prompt = f"""
Analyze the following database query results and provide insights:

Original Question: {question}

Query Results (showing up to 10 rows):
{results_text}

Total rows returned: {len(results)}

Provide a concise analysis in the same language as the question (Portuguese if Portuguese question):
1. Summary of findings
2. Key insights
3. Any notable patterns or anomalies
4. Recommendations if applicable

Keep the analysis brief and actionable.
"""
        
        response = self.model.generate_content(prompt)
        return response.text.strip()
    
    def get_schema_info(self) -> Dict[str, Any]:
        """Get database schema information"""
        schema = self.db_manager.get_schema()
        
        schema_info = {}
        for table_name in self.allowed_tables:
            schema_info[table_name] = self.db_manager.get_table_info(table_name)
        
        return schema_info
    
    def suggest_queries(self, category: str = None) -> List[str]:
        """Suggest example queries"""
        from prompts import EXAMPLE_QUERIES
        
        if category and category in EXAMPLE_QUERIES:
            return EXAMPLE_QUERIES[category]
        
        # Return all examples
        all_examples = []
        for queries in EXAMPLE_QUERIES.values():
            all_examples.extend(queries)
        
        return all_examples
    
    def batch_query(self, questions: List[str], user_id: str = "batch") -> List[Dict[str, Any]]:
        """Process multiple questions"""
        results = []
        for question in questions:
            results.append(self.query(question, user_id))
        return results


def create_agent(db_path: str = "./banco.db", api_key: Optional[str] = None) -> ECommerceAgent:
    """Factory function to create agent"""
    return ECommerceAgent(db_path, api_key)
