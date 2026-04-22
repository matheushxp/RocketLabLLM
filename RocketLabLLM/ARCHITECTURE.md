# Architecture & Technical Documentation

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User Applications                          │
│  (Web, Mobile, Desktop, CLI, Notebooks)                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Backend                            │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  REST API Endpoints                                   │   │
│  │  - POST /query (Single query)                        │   │
│  │  - POST /batch-query (Multiple queries)              │   │
│  │  - GET /schema (Database schema)                     │   │
│  │  - GET /examples (Example queries)                   │   │
│  │  - GET /health (Health check)                        │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                 ECommerceAgent (Core)                         │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  1. Input Validation                                 │   │
│  │     - Question length check                          │   │
│  │     - Rate limiting                                  │   │
│  │     - XSS prevention                                 │   │
│  │                                                       │   │
│  │  2. SQL Generation                                   │   │
│  │     - Gemini 2.5 Flash model                        │   │
│  │     - Database schema context                        │   │
│  │     - Prompt engineering                             │   │
│  │                                                       │   │
│  │  3. Query Validation & Security                      │   │
│  │     - SQL injection detection                        │   │
│  │     - Read-only enforcement                          │   │
│  │     - Allowed table verification                     │   │
│  │                                                       │   │
│  │  4. Query Execution                                  │   │
│  │     - Execute on SQLite                              │   │
│  │     - Result formatting                              │   │
│  │                                                       │   │
│  │  5. Analysis Generation                              │   │
│  │     - Gemini model analysis                          │   │
│  │     - Insight generation                             │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        ▼                ▼                ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   Guardrails │  │  Database    │  │   Prompts    │
│              │  │              │  │              │
│ - Validator  │  │ - Manager    │  │ - System     │
│ - Rate Limit │  │ - Connection │  │ - Examples   │
│ - Input      │  │ - Schema     │  │ - Analysis   │
└──────────────┘  └──────┬───────┘  └──────────────┘
                         │
                         ▼
                 ┌──────────────────┐
                 │   SQLite Database │
                 │   (banco.db)      │
                 │                   │
                 │ - dim_consumidores│
                 │ - dim_produtos    │
                 │ - dim_vendedores  │
                 │ - fat_pedidos     │
                 │ - fat_pedido_total│
                 │ - fat_itens_...   │
                 │ - fat_avaliacoes..│
                 └──────────────────┘
```

## Data Flow

### Request Flow
```
User Question
    ↓
1. Input Validation (Length, chars, rate limit)
    ↓
2. SQL Generation (via Gemini)
    ↓
3. Security Validation (Injection, read-only, tables)
    ↓
4. Query Execution (SQLite)
    ↓
5. Analysis Generation (via Gemini)
    ↓
Response (JSON)
```

## Core Components

### 1. Database Module (`database.py`)
```python
class DatabaseManager:
    - get_schema()          # Retrieve database schema
    - execute_query()       # Execute SELECT queries safely
    - get_table_info()      # Get table details
    - get_sample_data()     # Get sample rows
```

### 2. Agent Module (`agent.py`)
```python
class ECommerceAgent:
    - query()               # Process single question
    - batch_query()         # Process multiple questions
    - _generate_sql()       # Generate SQL via Gemini
    - _generate_analysis()  # Generate insights
    - get_schema_info()     # Get database schema
    - suggest_queries()     # Get example queries
```

### 3. Guardrails Module (`guardrails.py`)
```python
class QueryValidator:
    - is_read_only()        # Check if query is SELECT only
    - detect_sql_injection()# Detect malicious patterns
    - validate_table_names()# Ensure only allowed tables

class InputValidator:
    - validate_user_question() # Check user input
    - validate_generated_query()# Validate generated SQL

class RateLimiter:
    - is_allowed()          # Check rate limit
```

### 4. Prompts Module (`prompts.py`)
- `SYSTEM_PROMPT`: SQL generation instructions with schema
- `ANALYSIS_PROMPT`: Analysis generation template
- `EXAMPLE_QUERIES`: Reference queries by category

### 5. FastAPI Backend (`main.py`)
```python
Endpoints:
- POST /query          # Submit query
- POST /batch-query    # Submit multiple queries
- GET /schema          # Get schema info
- GET /examples        # Get example queries
- GET /health          # Health check
- GET /status          # Agent status
- GET /ping            # Connectivity check
```

## Security Architecture

### Multi-Layer Security

1. **Input Layer**
   - Length validation (max 500 chars)
   - Character filtering (no <, >, {, }, $)
   - Rate limiting (50 req/min per user)

2. **Generation Layer**
   - Controlled prompts to Gemini
   - Schema context provided
   - Output validation

3. **Validation Layer**
   - SQL syntax checking
   - Pattern matching for injection attempts
   - Keyword filtering (no INSERT, UPDATE, DELETE, DROP)
   - Table name whitelisting

4. **Execution Layer**
   - Read-only connections
   - Query parameterization
   - Result limiting (10,000 max rows)

### SQL Injection Prevention
```python
Blocked Patterns:
- Union-based injection
- Comment-based injection
- Stacked queries (;)
- Multi-line comments (/* */)
- Stored procedures (xp_, sp_)
- 1=1 type conditions

Detection Methods:
- Regex pattern matching
- Keyword whitelisting
- Table name validation
- Query structure analysis
```

## Database Schema

### Dimension Tables (Lookup)

#### dim_consumidores
- Customer master data
- Indexed on: id_consumidor (PK), nm_estado

#### dim_produtos
- Product master data
- Indexed on: id_produto (PK), nm_categoria

#### dim_vendedores
- Seller master data
- Indexed on: id_vendedor (PK), nm_estado

### Fact Tables (Transactional)

#### fat_pedidos
- Order header data
- Indexed on: id_pedido (PK), id_consumidor (FK), id_vendedor (FK)
- Key columns: dt_pedido, dt_entrega_prevista, tp_status_pedido

#### fat_pedido_total
- Order totals (denormalized)
- Indexed on: id_pedido (PK)

#### fat_itens_pedidos
- Order items
- Indexed on: id_pedido (FK), id_produto (FK), id_vendedor (FK)

#### fat_avaliacoes_pedidos
- Customer ratings and reviews
- Indexed on: id_pedido (FK), id_vendedor (FK)

## Performance Considerations

### Query Optimization
- Indexes on foreign keys
- Join optimization via database
- Result limiting to 10,000 rows
- Batch processing support

### Caching Strategy
- LRU cache for identical questions
- Schema caching (refreshed on startup)
- Example queries cached in memory

### Timeout Configuration
- API timeout: 30 seconds
- Model response timeout: 25 seconds
- Database query timeout: 10 seconds

## Error Handling

### Error Types & Recovery
```
Input Validation Error → Reject + Error message
SQL Generation Error → Retry or fallback query
Query Validation Error → Reject + Reason
Execution Error → Catch + Report
Analysis Error → Return results without analysis
API Error → HTTP error status
```

### Logging
- All queries logged with timestamp
- Failed attempts logged
- Performance metrics tracked
- Errors with full stack trace

## Scalability

### Horizontal Scaling
- Stateless API design
- Load balancer compatible
- Database connection pooling
- Distributed rate limiting

### Vertical Scaling
- Worker process scaling
- Memory optimization
- Connection pooling
- Query result streaming

## Testing Strategy

### Unit Tests
- Validator function tests
- Guard rail tests
- Schema query tests

### Integration Tests
- End-to-end query tests
- API endpoint tests
- Database connection tests

### Performance Tests
- Query latency benchmarks
- Throughput testing
- Concurrent request handling

## Deployment Options

### Local Development
- Single process
- File-based database
- Console logging

### Containerized
- Docker image
- Environment variables
- Volume mounts

### Cloud Production
- Kubernetes deployment
- Managed database
- Centralized logging

## Configuration

### Environment Variables
```
GOOGLE_API_KEY      # Gemini API key
DATABASE_PATH       # SQLite database path
API_HOST            # API host (0.0.0.0 for all)
API_PORT            # API port (8000 default)
LOG_LEVEL           # Logging level
ENVIRONMENT         # dev/prod
RATE_LIMIT_REQUESTS # Max requests per window
RATE_LIMIT_WINDOW   # Rate limit time window (seconds)
```

## Monitoring & Observability

### Metrics to Track
- Queries per minute
- Average query latency
- Error rate
- Cache hit rate
- Rate limit hits

### Logging
- Query + result summary
- Execution time
- Error details
- User identity

### Health Checks
- Database connectivity
- Model availability
- API responsiveness
- Memory usage

## Future Enhancements

### Potential Features
1. **Data Visualization**
   - Charts and graphs in responses
   - Export to Excel/PDF

2. **Advanced Analytics**
   - Trend analysis
   - Anomaly detection
   - Forecasting

3. **Multi-Language Support**
   - Portuguese, Spanish, English
   - Automatic language detection

4. **Authentication**
   - User authentication
   - API key management
   - Role-based access

5. **Query History**
   - Save favorite queries
   - Query templates
   - Shared queries

6. **Database Extension**
   - Support for PostgreSQL, MySQL
   - Multiple database connections
   - Cross-database queries
