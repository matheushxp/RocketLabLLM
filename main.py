"""
FastAPI backend for E-Commerce Text-to-SQL Agent
"""

import os
import logging
from typing import List, Optional, Dict, Any
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, BackgroundTasks, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from agent import ECommerceAgent
from guardrails import rate_limiter

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize agent (this will be created once at startup)
agent: Optional[ECommerceAgent] = None


# Request/Response models
class QueryRequest(BaseModel):
    question: str = Field(..., description="Natural language question", min_length=1, max_length=500)
    user_id: Optional[str] = Field(default="anonymous", description="User identifier for tracking")


class QueryResponse(BaseModel):
    success: bool
    question: str
    query: Optional[str] = None
    results: Optional[List[Dict[str, Any]]] = None
    row_count: Optional[int] = None
    analysis: Optional[str] = None
    error: Optional[str] = None


class BatchQueryRequest(BaseModel):
    questions: List[str] = Field(..., description="List of questions", min_items=1, max_items=10)
    user_id: Optional[str] = Field(default="batch", description="User identifier")


class SchemaResponse(BaseModel):
    tables: Dict[str, Any]


class HealthResponse(BaseModel):
    status: str
    database_connected: bool
    model_ready: bool
    allowed_tables: List[str]


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for FastAPI"""
    # Startup
    global agent
    try:
        agent = ECommerceAgent(db_path="./banco.db")
        logger.info("Agent initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize agent: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Application shutting down")


# Create FastAPI app
app = FastAPI(
    title="E-Commerce Text-to-SQL Agent API",
    description="Query e-commerce database using natural language",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail
        }
    )


# API Endpoints

@app.get("/", tags=["Health"])
async def root():
    """Root endpoint"""
    return {
        "message": "E-Commerce Text-to-SQL Agent API",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    return HealthResponse(
        status="healthy",
        database_connected=True,
        model_ready=True,
        allowed_tables=agent.allowed_tables
    )


@app.get("/schema", response_model=SchemaResponse, tags=["Database"])
async def get_schema():
    """Get database schema"""
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        schema = agent.get_schema_info()
        return SchemaResponse(tables=schema)
    except Exception as e:
        logger.error(f"Schema retrieval error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/examples", tags=["Database"])
async def get_examples(category: Optional[str] = None):
    """Get example queries"""
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        examples = agent.suggest_queries(category)
        return {
            "category": category,
            "examples": examples,
            "count": len(examples)
        }
    except Exception as e:
        logger.error(f"Error fetching examples: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/query", response_model=QueryResponse, tags=["Queries"])
async def process_query(request: QueryRequest):
    """
    Process a natural language query
    
    Example:
    ```json
    {
        "question": "Quais são os 10 produtos mais vendidos?",
        "user_id": "user123"
    }
    ```
    """
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        # Process query
        result = agent.query(request.question, request.user_id)
        
        return QueryResponse(
            success=result["success"],
            question=result["question"],
            query=result.get("query"),
            results=result.get("results"),
            row_count=result.get("row_count"),
            analysis=result.get("analysis"),
            error=result.get("error")
        )
    
    except Exception as e:
        logger.error(f"Query processing error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/batch-query", tags=["Queries"])
async def batch_query(request: BatchQueryRequest, background_tasks: BackgroundTasks):
    """
    Process multiple queries in batch
    
    Example:
    ```json
    {
        "questions": [
            "Quais são os 10 produtos mais vendidos?",
            "Qual é a receita total por categoria?"
        ],
        "user_id": "user123"
    }
    ```
    """
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        results = []
        for question in request.questions:
            result = agent.query(question, request.user_id)
            results.append(result)
        
        return {
            "success": True,
            "batch_size": len(results),
            "results": results
        }
    
    except Exception as e:
        logger.error(f"Batch query error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/status", tags=["Health"])
async def status():
    """Get agent status"""
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    return {
        "status": "operational",
        "database": "connected",
        "model": "gemini-2.5-flash",
        "tables": agent.allowed_tables,
        "rate_limiter": "enabled"
    }


# Health check endpoint for load balancers
@app.get("/ping", tags=["Health"])
async def ping():
    """Simple ping endpoint"""
    return {"pong": True}


if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("API_PORT", 8000))
    host = os.getenv("API_HOST", "0.0.0.0")
    
    uvicorn.run(
        app,
        host=host,
        port=port,
        log_level=os.getenv("LOG_LEVEL", "info")
    )
