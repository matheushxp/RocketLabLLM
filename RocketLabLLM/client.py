"""
Client library for E-Commerce Text-to-SQL Agent API
Simplifies integration with the agent's REST API
"""

import requests
import json
from typing import Dict, List, Any, Optional
import logging

logger = logging.getLogger(__name__)


class AgentClient:
    """Client for interacting with the Text-to-SQL Agent API"""
    
    def __init__(self, base_url: str = "http://localhost:8000", timeout: int = 30):
        """
        Initialize the API client
        
        Args:
            base_url: Base URL of the API
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """
        Make HTTP request to API
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint path
            **kwargs: Additional request parameters
            
        Returns:
            Response JSON as dictionary
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                timeout=self.timeout,
                **kwargs
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            raise
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check API health status
        
        Returns:
            Health status information
        """
        return self._make_request("GET", "/health")
    
    def query(self, question: str, user_id: str = "api_client") -> Dict[str, Any]:
        """
        Send a query to the agent
        
        Args:
            question: Natural language question
            user_id: User identifier
            
        Returns:
            Query results and analysis
        """
        payload = {
            "question": question,
            "user_id": user_id
        }
        
        return self._make_request(
            "POST",
            "/query",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
    
    def batch_query(self, questions: List[str], user_id: str = "batch_client") -> Dict[str, Any]:
        """
        Send multiple queries to the agent
        
        Args:
            questions: List of questions
            user_id: User identifier
            
        Returns:
            Batch query results
        """
        payload = {
            "questions": questions,
            "user_id": user_id
        }
        
        return self._make_request(
            "POST",
            "/batch-query",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
    
    def get_schema(self) -> Dict[str, Any]:
        """
        Get database schema information
        
        Returns:
            Database schema
        """
        return self._make_request("GET", "/schema")
    
    def get_examples(self, category: Optional[str] = None) -> Dict[str, Any]:
        """
        Get example queries
        
        Args:
            category: Optional category filter
            
        Returns:
            List of example queries
        """
        params = {}
        if category:
            params["category"] = category
        
        return self._make_request("GET", "/examples", params=params)
    
    def get_status(self) -> Dict[str, Any]:
        """
        Get agent status
        
        Returns:
            Agent status information
        """
        return self._make_request("GET", "/status")
    
    def ping(self) -> Dict[str, Any]:
        """
        Simple ping to verify connectivity
        
        Returns:
            Ping response
        """
        return self._make_request("GET", "/ping")
    
    def close(self):
        """Close the session"""
        self.session.close()
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()


class AgentClientAsync:
    """Asynchronous client for the Text-to-SQL Agent API"""
    
    def __init__(self, base_url: str = "http://localhost:8000", timeout: int = 30):
        """
        Initialize async client
        
        Args:
            base_url: Base URL of the API
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        
        try:
            import aiohttp
            self.session = None
        except ImportError:
            raise ImportError("aiohttp is required for async client. Install with: pip install aiohttp")
    
    async def __aenter__(self):
        """Context manager entry"""
        import aiohttp
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        if self.session:
            await self.session.close()
    
    async def query(self, question: str, user_id: str = "async_client") -> Dict[str, Any]:
        """
        Send query asynchronously
        
        Args:
            question: Natural language question
            user_id: User identifier
            
        Returns:
            Query results
        """
        if not self.session:
            raise RuntimeError("Session not initialized. Use 'async with' context manager.")
        
        payload = {
            "question": question,
            "user_id": user_id
        }
        
        url = f"{self.base_url}/query"
        async with self.session.post(url, json=payload) as resp:
            return await resp.json()
    
    async def batch_query(self, questions: List[str], user_id: str = "batch_async") -> Dict[str, Any]:
        """
        Send batch queries asynchronously
        
        Args:
            questions: List of questions
            user_id: User identifier
            
        Returns:
            Batch results
        """
        if not self.session:
            raise RuntimeError("Session not initialized. Use 'async with' context manager.")
        
        payload = {
            "questions": questions,
            "user_id": user_id
        }
        
        url = f"{self.base_url}/batch-query"
        async with self.session.post(url, json=payload) as resp:
            return await resp.json()


# Convenience functions

def query_agent(question: str, base_url: str = "http://localhost:8000") -> Dict[str, Any]:
    """
    Convenience function to query the agent
    
    Example:
        result = query_agent("Quais são os 10 produtos mais vendidos?")
    """
    with AgentClient(base_url) as client:
        return client.query(question)


def get_agent_status(base_url: str = "http://localhost:8000") -> Dict[str, Any]:
    """
    Convenience function to check agent status
    """
    with AgentClient(base_url) as client:
        return client.get_status()


if __name__ == "__main__":
    # Example usage
    client = AgentClient()
    
    try:
        # Health check
        print("Health check:", client.health_check())
        
        # Simple query
        result = client.query("Quais são os 10 produtos mais vendidos?")
        print("\nQuery Result:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        
        # Batch query
        batch_result = client.batch_query([
            "Quantos pedidos temos?",
            "Qual é a receita total?"
        ])
        print("\nBatch Result:")
        print(json.dumps(batch_result, indent=2, ensure_ascii=False))
    
    finally:
        client.close()
