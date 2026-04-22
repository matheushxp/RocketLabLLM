"""
Security guardrails for Text-to-SQL agent
Validates queries and prevents SQL injection and unauthorized operations
"""

import re
from typing import Tuple
import logging

logger = logging.getLogger(__name__)


class QueryValidator:
    """Validates SQL queries for safety"""
    
    # Dangerous SQL keywords that modify data
    DANGEROUS_KEYWORDS = {
        'INSERT', 'UPDATE', 'DELETE', 'DROP', 'ALTER',
        'TRUNCATE', 'CREATE', 'REPLACE', 'ATTACH', 'DETACH'
    }
    
    # Allowed keywords for read-only operations
    SAFE_KEYWORDS = {'SELECT', 'FROM', 'WHERE', 'JOIN', 'LEFT', 'RIGHT',
                     'INNER', 'OUTER', 'GROUP', 'ORDER', 'LIMIT', 'HAVING',
                     'AND', 'OR', 'NOT', 'IN', 'LIKE', 'BETWEEN', 'IS', 'NULL'}
    
    # SQL injection patterns to block
    INJECTION_PATTERNS = [
        r"('\s*OR\s*'1'\s*=\s*'1')",  # OR '1'='1'
        r"(--\s*$)",                    # SQL comments
        r"(;.*$)",                      # Stacked queries
        r"(/\*.*\*/)",                  # Multi-line comments
        r"(xp_|sp_)",                   # Stored procedures
        r"(exec\s*\(|execute\s*\()",   # Exec functions
    ]
    
    @staticmethod
    def is_read_only(query: str) -> bool:
        """Check if query only contains read-only operations"""
        # Normalize query
        query_normalized = query.strip().upper()
        
        # Check for dangerous keywords
        for keyword in QueryValidator.DANGEROUS_KEYWORDS:
            if re.search(rf'\b{keyword}\b', query_normalized):
                logger.warning(f"Query contains dangerous keyword: {keyword}")
                return False
        
        # Ensure query starts with SELECT
        if not query_normalized.startswith('SELECT'):
            logger.warning("Query does not start with SELECT")
            return False
        
        return True
    
    @staticmethod
    def detect_sql_injection(query: str) -> Tuple[bool, str]:
        """Detect potential SQL injection attempts"""
        query_upper = query.upper()
        
        for pattern in QueryValidator.INJECTION_PATTERNS:
            if re.search(pattern, query, re.IGNORECASE):
                logger.warning(f"Potential SQL injection detected: {pattern}")
                return True, f"Potential SQL injection detected: {pattern}"
        
        # Check for suspicious patterns
        suspicious_patterns = [
            (r'union\s+select', "UNION SELECT detected"),
            (r'1\s*=\s*1', "'1'='1' pattern detected"),
            (r'script|javascript', "Script tag detected"),
        ]
        
        for pattern, msg in suspicious_patterns:
            if re.search(pattern, query, re.IGNORECASE):
                logger.warning(f"Suspicious pattern: {msg}")
                return True, msg
        
        return False, ""
    
    @staticmethod
    def validate_table_names(query: str, allowed_tables: list) -> Tuple[bool, str]:
        """Validate that query only references allowed tables"""
        # Extract table names from query
        # This is a simple extraction; production code should use proper SQL parsing
        from_pattern = r'FROM\s+(\w+)'
        join_pattern = r'JOIN\s+(\w+)'
        
        tables_in_query = re.findall(from_pattern, query, re.IGNORECASE)
        tables_in_query.extend(re.findall(join_pattern, query, re.IGNORECASE))
        
        for table in tables_in_query:
            if table not in allowed_tables:
                logger.warning(f"Query references unauthorized table: {table}")
                return False, f"Table '{table}' is not authorized"
        
        return True, ""
    
    @staticmethod
    def sanitize_query(query: str) -> str:
        """Basic sanitization of query string"""
        # Remove leading/trailing whitespace
        query = query.strip()
        
        # Normalize whitespace
        query = re.sub(r'\s+', ' ', query)
        
        return query


class InputValidator:
    """Validates user input before processing"""
    
    MAX_QUERY_LENGTH = 2000
    MAX_USER_QUESTION_LENGTH = 500
    
    @staticmethod
    def validate_user_question(question: str) -> Tuple[bool, str]:
        """Validate user question"""
        if not question or len(question.strip()) == 0:
            return False, "Question cannot be empty"
        
        if len(question) > InputValidator.MAX_USER_QUESTION_LENGTH:
            return False, f"Question exceeds maximum length of {InputValidator.MAX_USER_QUESTION_LENGTH} characters"
        
        # Basic XSS prevention
        dangerous_chars = ['<', '>', '{', '}', '$']
        if any(char in question for char in dangerous_chars):
            return False, "Question contains invalid characters"
        
        return True, ""
    
    @staticmethod
    def validate_generated_query(query: str, allowed_tables: list) -> Tuple[bool, str]:
        """Validate generated SQL query"""
        if not query or len(query.strip()) == 0:
            return False, "Generated query is empty"
        
        if len(query) > InputValidator.MAX_QUERY_LENGTH:
            return False, f"Query exceeds maximum length of {InputValidator.MAX_QUERY_LENGTH} characters"
        
        # Sanitize
        query = QueryValidator.sanitize_query(query)
        
        # Check if read-only
        if not QueryValidator.is_read_only(query):
            return False, "Only SELECT queries are allowed (read-only)"
        
        # Check for SQL injection
        is_injection, msg = QueryValidator.detect_sql_injection(query)
        if is_injection:
            return False, msg
        
        # Validate table names
        valid, msg = QueryValidator.validate_table_names(query, allowed_tables)
        if not valid:
            return False, msg
        
        return True, ""


class RateLimiter:
    """Simple rate limiting to prevent abuse"""
    
    def __init__(self, max_requests: int = 100, time_window: int = 60):
        """Initialize rate limiter (requests per time_window seconds)"""
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = {}  # Store request timestamps by user/IP
    
    def is_allowed(self, identifier: str) -> bool:
        """Check if request is allowed for identifier"""
        import time
        current_time = time.time()
        
        if identifier not in self.requests:
            self.requests[identifier] = []
        
        # Remove old requests outside time window
        self.requests[identifier] = [
            req_time for req_time in self.requests[identifier]
            if current_time - req_time < self.time_window
        ]
        
        # Check if limit exceeded
        if len(self.requests[identifier]) >= self.max_requests:
            logger.warning(f"Rate limit exceeded for {identifier}")
            return False
        
        # Add current request
        self.requests[identifier].append(current_time)
        return True


# Initialize validators
query_validator = QueryValidator()
input_validator = InputValidator()
rate_limiter = RateLimiter(max_requests=50, time_window=60)
