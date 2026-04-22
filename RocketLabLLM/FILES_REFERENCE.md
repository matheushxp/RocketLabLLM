# PROJECT FILES REFERENCE

## 📂 Complete File Structure

### Core Application Files

#### `agent.py` (7.8 KB)
Main agent class that orchestrates the Text-to-SQL workflow
- ECommerceAgent class with query() and batch_query() methods
- Gemini model integration
- Analysis generation
- Schema retrieval

#### `main.py` (7.3 KB)
FastAPI application backend with REST API endpoints
- 8 API endpoints for queries and information retrieval
- CORS middleware configuration
- Health checks and status endpoints
- Lifespan context manager for startup/shutdown

#### `database.py` (6.5 KB)
Database connection and query execution management
- DatabaseManager class
- SQLite connection pooling
- Safe query execution
- Schema introspection
- SCHEMA_CONTEXT for LLM

#### `guardrails.py` (7.3 KB)
Security validation and attack prevention
- QueryValidator: SQL injection detection, read-only enforcement
- InputValidator: User input and query validation
- RateLimiter: Request rate limiting
- Comprehensive pattern matching for security

#### `prompts.py` (5.2 KB)
LLM prompt templates and engineering
- SYSTEM_PROMPT: SQL generation instructions with schema
- ANALYSIS_PROMPT: Analysis generation template
- EXAMPLE_QUERIES: Reference queries by category (30+ examples)
- Helper functions for prompt generation

#### `config.py` (1.8 KB)
Configuration management
- Config class with environment variables
- DevelopmentConfig, ProductionConfig, TestingConfig
- Settings for API, database, logging, rate limiting
- get_config() factory function

#### `client.py` (8.2 KB)
REST API client library for integration
- AgentClient: Synchronous REST client
- AgentClientAsync: Asynchronous client with aiohttp
- Convenience functions for common operations
- Context manager support for resource management

### Testing & Examples

#### `test_agent.py` (4.4 KB)
Comprehensive test suite
- test_agent() function testing all categories
- test_single_query() for specific queries
- Tests for all 5 analysis categories
- Sample output formatting

#### `notebook.ipynb` (6.7 KB)
Interactive Jupyter notebook
- Setup and initialization
- Database schema exploration
- Example queries for each category
- Batch processing examples
- Custom query demonstration
- Data visualization examples

### Configuration Files

#### `requirements.txt` (163 bytes)
Python package dependencies
- fastapi, uvicorn, python-dotenv
- google-generativeai, pydantic
- python-multipart

#### `.env.example` (280 bytes)
Environment variable template
- GOOGLE_API_KEY
- DATABASE_PATH
- API configuration
- Logging settings

#### `Dockerfile` (766 bytes)
Docker container image definition
- Python 3.10 slim base
- Dependencies installation
- Health checks
- Port exposure (8000)

#### `docker-compose.yml` (687 bytes)
Docker Compose orchestration
- Service configuration
- Environment variables
- Volume mounts
- Health checks
- Network setup

#### `.gitignore` (541 bytes)
Git ignore patterns
- Python cache files
- Virtual environments
- IDE files
- Environment files
- Database files
- Logs and test artifacts

### Documentation Files

#### `README.md` (4.6 KB)
Project overview and main documentation
- Features and capabilities
- Query categories
- Quick start guide
- Installation instructions
- Example usage (cURL, Python)
- Project structure
- Security features

#### `QUICKSTART.md` (4.2 KB)
5-minute quick start guide
- Environment setup
- API key configuration
- Database verification
- Testing
- Starting the API
- Usage examples for Python, cURL, Jupyter
- Troubleshooting

#### `EXAMPLES.md` (5.6 KB)
Comprehensive example queries and usage patterns
- 30+ example queries across all 5 categories
- Sales, delivery, satisfaction, customer, seller analysis
- Testing with cURL, Python, JavaScript
- Expected response format
- Performance notes
- Troubleshooting tips

#### `INTEGRATION.md` (12.2 KB)
Integration guide for various platforms
- Python direct integration
- JavaScript/Node.js client
- React component example
- Vue.js component example
- Backend frameworks (Flask, Django, FastAPI)
- Data visualization (Pandas, Plotly)
- Error handling patterns
- Performance optimization
- Security considerations
- Monitoring and logging

#### `DEPLOYMENT.md` (7.0 KB)
Production deployment guide
- Local development setup
- Docker deployment
- Docker Compose
- Production deployment (Gunicorn, Supervisor, Systemd)
- Cloud deployment (Google Cloud Run, AWS Lambda, Heroku)
- Database management and backups
- Monitoring and logging
- Load balancing configuration
- Security considerations
- Troubleshooting guide

#### `ARCHITECTURE.md` (11.1 KB)
Technical architecture and design documentation
- System architecture diagram (ASCII art)
- Data flow diagrams
- Core components overview
- Security architecture with 4 layers
- Database schema documentation
- Performance considerations
- Scalability options
- Testing strategy
- Deployment options
- Configuration reference
- Monitoring and observability
- Future enhancement suggestions

#### `PROJECT_SUMMARY.md` (11.2 KB)
This project completion summary
- Project objective
- Deliverables checklist
- Feature coverage
- Security features
- Usage methods
- Technology stack
- Performance characteristics
- Project structure
- Integration points
- Configuration options
- Testing coverage
- Deployment options
- Support information

### Additional Files

#### `analyze_db.py` (Generated)
Database schema analyzer script
- Analyzes banco.db structure
- Lists all tables and columns
- Shows row counts
- Displays sample data

#### `banco.db` (SQLite Database)
Production e-commerce database
- 7 tables with 100+ thousand rows
- Customer, product, seller dimensions
- Order, item, and rating facts
- Pre-populated with test data

---

## 📊 File Statistics

| Category | Files | Total KB |
|----------|-------|----------|
| Core Application | 6 | ~44 KB |
| Testing | 2 | ~11 KB |
| Configuration | 4 | ~2 KB |
| Documentation | 7 | ~56 KB |
| **Total** | **19** | **~113 KB** |

## 🎯 File Purpose Matrix

| Purpose | Files |
|---------|-------|
| **API/Backend** | main.py, agent.py, database.py |
| **Security** | guardrails.py, config.py |
| **AI/LLM** | prompts.py, agent.py |
| **Client Library** | client.py |
| **Configuration** | config.py, .env.example, requirements.txt |
| **Deployment** | Dockerfile, docker-compose.yml, .gitignore |
| **Testing** | test_agent.py, notebook.ipynb |
| **Documentation** | README.md, QUICKSTART.md, EXAMPLES.md, etc. |
| **Database** | banco.db (external) |

## 📖 Documentation Reading Order

For **first-time users**:
1. README.md - Overview
2. QUICKSTART.md - Setup (5 min)
3. test_agent.py - Run tests
4. EXAMPLES.md - Try queries
5. notebook.ipynb - Interactive exploration

For **developers integrating the agent**:
1. INTEGRATION.md - Integration patterns
2. client.py - Client API reference
3. EXAMPLES.md - Query format examples
4. main.py - REST API endpoints

For **operators/DevOps**:
1. DEPLOYMENT.md - Deployment options
2. Dockerfile & docker-compose.yml - Containers
3. config.py - Configuration management
4. ARCHITECTURE.md - System design

For **security review**:
1. guardrails.py - Security implementation
2. ARCHITECTURE.md - Security layers
3. main.py - API security (CORS, headers)
4. agent.py - Input validation

## 🚀 Quick File Navigation

**Want to...** | **See file...**
---|---
...run the agent? | main.py (FastAPI)
...understand security? | guardrails.py
...configure it? | config.py, .env.example
...integrate it? | client.py, INTEGRATION.md
...deploy it? | Dockerfile, DEPLOYMENT.md
...try it out? | test_agent.py, notebook.ipynb
...see examples? | EXAMPLES.md
...understand the design? | ARCHITECTURE.md

## 📝 File Naming Convention

- `*.py` - Python source code
- `*.md` - Markdown documentation
- `*.txt` - Plain text (requirements)
- `*.yml` - YAML configuration (Docker)
- `.*` - Hidden config files (.env, .gitignore)
- `.ipynb` - Jupyter notebook

## ✅ Files Ready for Production

All files are production-ready and include:
- ✅ Error handling
- ✅ Logging
- ✅ Security validations
- ✅ Documentation
- ✅ Type hints (where applicable)
- ✅ Configuration management
- ✅ Proper resource cleanup

---

**Last Updated**: 2026-04-22
**Total Project Files**: 19 + banco.db
**Estimated Setup Time**: 5 minutes
**Status**: Ready for Development, Testing, and Production Deployment
