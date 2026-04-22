# 🎯 E-Commerce Text-to-SQL Agent - Complete Guide

Welcome to the E-Commerce Text-to-SQL Agent project! This is a comprehensive AI-powered system that enables non-technical users to query an e-commerce database using natural language.

## 🚀 Getting Started in 5 Minutes

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your API key
export GOOGLE_API_KEY="your-gemini-api-key"

# 3. Run the agent
python -m uvicorn main:app --reload --port 8000

# 4. Visit the API docs
# http://localhost:8000/docs
```

**First time?** → Start with [QUICKSTART.md](QUICKSTART.md)

---

## 📚 Documentation Map

### 🏠 For Everyone
| Document | Purpose | Time |
|----------|---------|------|
| [README.md](README.md) | Project overview & features | 5 min |
| [QUICKSTART.md](QUICKSTART.md) | Setup guide | 5 min |
| [EXAMPLES.md](EXAMPLES.md) | Query examples | 10 min |

### 👨‍💻 For Developers
| Document | Purpose | Time |
|----------|---------|------|
| [INTEGRATION.md](INTEGRATION.md) | How to integrate into apps | 15 min |
| [API Docs](http://localhost:8000/docs) | Interactive API reference | N/A |
| [client.py](client.py) | Python client library | 10 min |

### 🏗️ For Architects
| Document | Purpose | Time |
|----------|---------|------|
| [ARCHITECTURE.md](ARCHITECTURE.md) | System design & security | 15 min |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Technical specs | 10 min |
| [FILES_REFERENCE.md](FILES_REFERENCE.md) | Code structure | 5 min |

### 🚀 For DevOps/Operations
| Document | Purpose | Time |
|----------|---------|------|
| [DEPLOYMENT.md](DEPLOYMENT.md) | Production deployment | 20 min |
| [Dockerfile](Dockerfile) | Container setup | 2 min |
| [docker-compose.yml](docker-compose.yml) | Multi-container setup | 2 min |

---

## 🎯 What Can You Do?

### 📊 Sales Analysis
```
"Quais são os 10 produtos mais vendidos?"
"Qual é a receita total por categoria?"
"Qual foi a receita do mês passado?"
```

### 🚚 Delivery Analytics
```
"Quantos pedidos temos por status?"
"Qual é o percentual de pedidos entregues no prazo?"
"Quais estados têm maior atraso?"
```

### ⭐ Customer Satisfaction
```
"Qual é a nota média dos pedidos?"
"Top 10 vendedores com melhor avaliação"
"Categorias com mais reclamações"
```

### 👥 Customer Insights
```
"Estados com maior volume de pedidos"
"Qual é o ticket médio por estado?"
"Quais são os clientes mais valiosos?"
```

### 🏪 Seller Performance
```
"Quais produtos são mais vendidos por estado?"
"Categorias com maior taxa de avaliação negativa"
"Qual é a performance de cada vendedor?"
```

**See [EXAMPLES.md](EXAMPLES.md) for 30+ example queries!**

---

## 🛠️ Core Files

### Application Logic
- **[agent.py](agent.py)** - Main AI agent orchestrating queries
- **[main.py](main.py)** - REST API backend (FastAPI)
- **[database.py](database.py)** - Database management
- **[guardrails.py](guardrails.py)** - Security & validation

### AI & Prompts
- **[prompts.py](prompts.py)** - LLM system prompts
- **[config.py](config.py)** - Configuration management
- **[client.py](client.py)** - Python API client

### Testing
- **[test_agent.py](test_agent.py)** - Test suite
- **[notebook.ipynb](notebook.ipynb)** - Interactive Jupyter

### Deployment
- **[Dockerfile](Dockerfile)** - Container image
- **[docker-compose.yml](docker-compose.yml)** - Docker Compose

---

## 🌐 Usage Methods

### 1️⃣ Python Script (Local)
```python
from agent import ECommerceAgent
agent = ECommerceAgent()
result = agent.query("Quantos pedidos temos?")
print(result['results'])
```

### 2️⃣ REST API (HTTP)
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "Top 10 produtos?"}'
```

### 3️⃣ Web Browser
```
Visit http://localhost:8000/docs
(Interactive Swagger UI)
```

### 4️⃣ Jupyter Notebook
```bash
jupyter notebook notebook.ipynb
```

### 5️⃣ Python Client Library
```python
from client import AgentClient
with AgentClient() as client:
    result = client.query("Quantos pedidos?")
```

---

## 📋 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/query` | POST | Submit a single question |
| `/batch-query` | POST | Submit multiple questions |
| `/schema` | GET | Get database schema |
| `/examples` | GET | Get example queries |
| `/health` | GET | Health check |
| `/status` | GET | Agent status |
| `/docs` | GET | API documentation |

---

## 🔒 Security Features

✅ **SQL Injection Prevention** - Pattern detection + validation
✅ **Read-Only Enforcement** - Blocks INSERT/UPDATE/DELETE
✅ **Input Validation** - Length limits + character filtering
✅ **Rate Limiting** - 50 requests/minute per user
✅ **API Key Management** - Environment variable based
✅ **Query Whitelisting** - Table name validation
✅ **XSS Protection** - Input sanitization

**See [ARCHITECTURE.md](ARCHITECTURE.md) for security architecture**

---

## 🚀 Quick Commands

### Setup
```bash
python -m venv venv          # Create virtual environment
source venv/bin/activate     # Activate (Windows: venv\Scripts\activate)
pip install -r requirements.txt  # Install dependencies
cp .env.example .env         # Create environment file
export GOOGLE_API_KEY="xxx"  # Set API key
```

### Run
```bash
python -m uvicorn main:app --reload  # Start API
python test_agent.py                  # Run tests
jupyter notebook notebook.ipynb       # Open notebook
python test_agent.py "Your question"  # Test specific query
```

### Docker
```bash
docker build -t agent:latest .       # Build image
docker run -p 8000:8000 agent:latest # Run container
docker-compose up -d                  # Run with Compose
```

---

## 📊 Response Format

All API responses follow this format:

```json
{
  "success": true,
  "question": "Quais são os 10 produtos mais vendidos?",
  "query": "SELECT p.nm_produto, COUNT(*) as qty FROM ...",
  "results": [
    {"nm_produto": "Product A", "qty": 150},
    {"nm_produto": "Product B", "qty": 145}
  ],
  "row_count": 10,
  "analysis": "The top-selling products are..."
}
```

---

## 🎓 Learning Path

### Beginner (15 minutes)
1. Read [README.md](README.md)
2. Follow [QUICKSTART.md](QUICKSTART.md)
3. Try examples from [EXAMPLES.md](EXAMPLES.md)

### Intermediate (1 hour)
1. Study [INTEGRATION.md](INTEGRATION.md)
2. Review [client.py](client.py)
3. Run [notebook.ipynb](notebook.ipynb)

### Advanced (2 hours)
1. Read [ARCHITECTURE.md](ARCHITECTURE.md)
2. Review [guardrails.py](guardrails.py)
3. Study [main.py](main.py) implementation

### Operations (1 hour)
1. Review [DEPLOYMENT.md](DEPLOYMENT.md)
2. Prepare [Dockerfile](Dockerfile)
3. Plan infrastructure

---

## ❓ Troubleshooting

### "GOOGLE_API_KEY not set"
```bash
export GOOGLE_API_KEY="your-key"
# Verify: echo $GOOGLE_API_KEY
```

### "banco.db not found"
```bash
ls -lh banco.db  # Check if file exists
# If not, copy it to project root
```

### "Port 8000 already in use"
```bash
python -m uvicorn main:app --port 8001  # Use different port
```

### API not responding
```bash
curl http://localhost:8000/ping  # Check connectivity
```

**See [DEPLOYMENT.md](DEPLOYMENT.md) for more troubleshooting**

---

## 📞 Getting Help

### Documentation
- **Setup issues** → [QUICKSTART.md](QUICKSTART.md)
- **Integration questions** → [INTEGRATION.md](INTEGRATION.md)
- **Deployment help** → [DEPLOYMENT.md](DEPLOYMENT.md)
- **Technical details** → [ARCHITECTURE.md](ARCHITECTURE.md)
- **Code reference** → [FILES_REFERENCE.md](FILES_REFERENCE.md)

### Interactive Help
- **API docs** → http://localhost:8000/docs (Swagger UI)
- **ReDoc** → http://localhost:8000/redoc
- **Python shell** → `python test_agent.py`

---

## 📈 Performance Tips

| Aspect | Tip |
|--------|-----|
| First Query | 2-3 seconds (model loading) |
| Subsequent | 1-2 seconds |
| Large Results | May take longer |
| Batch Queries | More efficient for multiple questions |

---

## 🎯 Next Steps

- [ ] Set up environment and install dependencies
- [ ] Configure Gemini API key
- [ ] Run test suite to verify setup
- [ ] Try example queries
- [ ] Review documentation for your use case
- [ ] Integrate into your application
- [ ] Deploy to production

---

## 📊 Project Stats

| Metric | Value |
|--------|-------|
| Core Files | 6 |
| Documentation Files | 8 |
| Configuration Files | 4 |
| Total Lines of Code | 2,500+ |
| API Endpoints | 8 |
| Example Queries | 30+ |
| Database Tables | 7 |
| Security Layers | 4 |

---

## 🎉 You're All Set!

Everything is ready to use. Choose your path:

👤 **I just want to use it** → [QUICKSTART.md](QUICKSTART.md)
👨‍💻 **I want to integrate it** → [INTEGRATION.md](INTEGRATION.md)
🚀 **I want to deploy it** → [DEPLOYMENT.md](DEPLOYMENT.md)
🏗️ **I want to understand it** → [ARCHITECTURE.md](ARCHITECTURE.md)

---

**Happy querying! 🚀**

*For detailed information, see the documentation files listed above.*
