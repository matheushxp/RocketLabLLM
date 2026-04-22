# E-Commerce Text-to-SQL Agent

An AI-powered agent that enables non-technical users to query an e-commerce database using natural language (Text-to-SQL). Built with Gemini 2.5 Flash, LangChain, and FastAPI.

## 📋 Features

- **Natural Language Queries**: Ask questions in Portuguese or English
- **Multiple Analysis Categories**: Sales, Delivery, Satisfaction, Customers, Sellers
- **Security Guardrails**: SQL injection prevention, read-only enforcement
- **REST API**: FastAPI endpoints for easy integration
- **Real-time Analysis**: Execute queries instantly against SQLite database

## 🎯 Query Categories

### Sales & Revenue Analysis
- Top 10 products most sold
- Total revenue by product category
- Monthly revenue trends

### Delivery & Logistics
- Orders by status
- On-time delivery percentage by state
- Average delivery time

### Satisfaction & Reviews
- Average product ratings
- Top 10 sellers by rating
- Negative review categories

### Customer Analysis
- States by order volume
- Average ticket by state
- States with most delays

### Seller & Product Analysis
- Top products by state
- Categories with highest negative reviews
- Seller performance metrics

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Gemini API key (get it from [Google AI Studio](https://aistudio.google.com/app/apikeys))

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ecommerce-text-to-sql-agent.git
cd ecommerce-text-to-sql-agent
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Place database file**
- Copy `banco.db` to the project root directory

5. **Configure API key**
```bash
export GOOGLE_API_KEY="your-gemini-api-key"
# On Windows: set GOOGLE_API_KEY=your-gemini-api-key
```

### Running the Application

**Start FastAPI server:**
```bash
python -m uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

**Interactive API Documentation:**
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📝 Example Queries

### Via cURL

```bash
# Sales Analysis
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"query": "Quais são os 10 produtos mais vendidos?"}'

# Delivery Analysis
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"query": "Quantos pedidos temos por status?"}'

# Customer Analysis
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"query": "Qual é o ticket médio por estado?"}'
```

### Via Python

```python
from agent import ECommerceAgent

agent = ECommerceAgent()
result = agent.query("Qual é a receita total por categoria?")
print(result)
```

## 🏗️ Project Structure

```
.
├── main.py                 # FastAPI app entry point
├── agent.py               # Main agent logic
├── database.py            # SQLite connection & schema
├── guardrails.py          # Security & validation
├── prompts.py             # LLM prompt templates
├── banco.db               # SQLite database (add manually)
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── .env.example           # Environment variables template
```

## 🔒 Security Features

- ✅ SQL Injection Prevention via query validation
- ✅ Read-only enforcement (blocks INSERT/UPDATE/DELETE)
- ✅ Input sanitization & length limits
- ✅ Query whitelist for sensitive operations
- ✅ Rate limiting on API endpoints

## 🧪 Testing

Test queries are provided in `examples/test_queries.txt`. Run them to verify the agent works correctly.

## 📊 Database Schema

The agent works with these 7 tables:
- `dim_consumidores` - Customer dimension
- `dim_produtos` - Product dimension
- `dim_vendedores` - Seller dimension
- `fat_pedidos` - Order facts
- `fat_pedido_total` - Order totals
- `fat_itens_pedidos` - Order items
- `fat_avaliacoes_pedidos` - Order ratings

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - see LICENSE file for details

## 👤 Author

Created as part of RocketLab LLM project

## 📧 Support

For issues and questions, please open an issue on GitHub.

---

**Happy querying! 🚀**
