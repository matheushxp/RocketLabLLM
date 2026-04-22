# Quick Start Guide

## ⚡ 5-Minute Setup

### 1. Environment Setup
```bash
# Clone repository
git clone https://github.com/yourusername/ecommerce-text-to-sql-agent.git
cd ecommerce-text-to-sql-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Gemini API Key
```bash
# Get your API key from: https://aistudio.google.com/app/apikeys

# Option A: Set environment variable
export GOOGLE_API_KEY="your-api-key-here"

# Option B: Create .env file
cp .env.example .env
# Edit .env and add your key
```

### 3. Verify Database
```bash
# Ensure banco.db is in the project root
ls -lh banco.db
```

### 4. Run Tests
```bash
# Test the agent
python test_agent.py

# Test specific query
python test_agent.py "Quais são os 10 produtos mais vendidos?"
```

### 5. Start API Server
```bash
# Start FastAPI server
python -m uvicorn main:app --reload --port 8000

# API will be available at:
# - Docs: http://localhost:8000/docs
# - ReDoc: http://localhost:8000/redoc
# - API: http://localhost:8000
```

## 📚 Usage Examples

### Python Script
```python
from agent import ECommerceAgent

agent = ECommerceAgent()
result = agent.query("Qual é a receita total por categoria?")

print(f"Success: {result['success']}")
print(f"Results: {result['results']}")
print(f"Analysis: {result['analysis']}")
```

### cURL Request
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Quais são os 10 produtos mais vendidos?",
    "user_id": "test_user"
  }'
```

### Jupyter Notebook
```bash
jupyter notebook notebook.ipynb
```

## 🐳 Docker Deployment

```bash
# Build image
docker build -t ecommerce-agent:latest .

# Run container
docker run -p 8000:8000 \
  -e GOOGLE_API_KEY="your-key" \
  -v $(pwd)/banco.db:/app/banco.db \
  ecommerce-agent:latest

# Or use Docker Compose
docker-compose up -d
```

## 📝 Query Categories

### Sales Analysis
- Top products
- Revenue by category
- Monthly revenue

### Delivery Analysis
- Orders by status
- On-time delivery rate
- Delays by state

### Customer Satisfaction
- Average ratings
- Top sellers by rating
- Negative reviews

### Customer Analysis
- States by volume
- Average ticket
- Customer segmentation

### Seller Performance
- Products by state
- Review rates
- Sales metrics

See `EXAMPLES.md` for more queries!

## 🔧 Troubleshooting

### Issue: "GOOGLE_API_KEY not set"
```bash
# Verify key is set
echo $GOOGLE_API_KEY

# Set it
export GOOGLE_API_KEY="your-key"
```

### Issue: "banco.db not found"
```bash
# Make sure database is in project root
ls -lh banco.db

# Or specify path in code
agent = ECommerceAgent(db_path="/path/to/banco.db")
```

### Issue: Port 8000 already in use
```bash
# Use different port
python -m uvicorn main:app --port 8001

# Or kill process using port 8000
lsof -i :8000 | grep LISTEN | awk '{print $2}' | xargs kill -9
```

## 📚 Documentation

- **README.md** - Project overview and features
- **EXAMPLES.md** - Example queries for testing
- **DEPLOYMENT.md** - Production deployment guide
- **API Docs** - Available at `/docs` endpoint

## 🚀 Next Steps

1. ✅ Set up environment and dependencies
2. ✅ Test with provided examples
3. ✅ Integrate with your application
4. 📊 Monitor usage and performance
5. 🚀 Deploy to production

## ❓ Getting Help

If you encounter issues:

1. Check `.env` is properly configured
2. Verify banco.db exists and is readable
3. Test with: `python test_agent.py`
4. Check logs: `tail -f *.log`
5. Review EXAMPLES.md for query formats

## 🎯 Performance Tips

- First query: 2-3 seconds (model initialization)
- Subsequent queries: 1-2 seconds
- Large results: May take longer
- Rate limit: 50 requests/minute (configurable)

## 📞 Support

For issues, create a GitHub issue with:
- Error message
- Query attempted
- .env configuration (without API key)
- Python version
- OS information
