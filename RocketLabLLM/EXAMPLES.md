# Example Test Queries

This document contains example queries you can use to test the E-Commerce Text-to-SQL Agent.

## Sales & Revenue Analysis

### Top 10 Products
```
Question: Quais são os 10 produtos mais vendidos?
English: What are the 10 best-selling products?
```

### Revenue by Category
```
Question: Qual é a receita total por categoria?
English: What is the total revenue by product category?
```

### Monthly Revenue
```
Question: Qual foi a receita do mês passado?
English: What was the revenue last month?
```

### Top Sellers
```
Question: Quais são os 10 vendedores com maior faturamento?
English: Who are the top 10 sellers by revenue?
```

## Delivery & Logistics Analysis

### Orders by Status
```
Question: Quantos pedidos temos por status?
English: How many orders do we have by status?
```

### On-Time Delivery Percentage
```
Question: Qual é o percentual de pedidos entregues no prazo?
English: What is the percentage of on-time deliveries?
```

### States with Most Delays
```
Question: Quais estados têm maior atraso na entrega?
English: Which states have the most delivery delays?
```

### Average Delivery Time
```
Question: Qual é o tempo médio de entrega por estado?
English: What is the average delivery time by state?
```

## Satisfaction & Reviews Analysis

### Average Rating
```
Question: Qual é a nota média dos pedidos?
English: What is the average order rating?
```

### Top Sellers by Rating
```
Question: Top 10 vendedores com melhor avaliação
English: Top 10 sellers with best ratings
```

### Negative Reviews by Category
```
Question: Categorias com mais avaliações negativas
English: Categories with most negative reviews
```

### Rating Distribution
```
Question: Qual é a distribuição de avaliações?
English: What is the distribution of ratings?
```

## Customer Analysis

### States by Order Volume
```
Question: Estados com maior volume de pedidos
English: States with highest order volume
```

### Average Ticket by State
```
Question: Qual é o ticket médio por estado?
English: What is the average ticket value by state?
```

### States with Most Delays
```
Question: Estados com maior atraso
English: States with most delays
```

### Most Valuable Customers
```
Question: Quais são os 10 clientes mais valiosos?
English: Who are the 10 most valuable customers?
```

### New Customers
```
Question: Quantos clientes novos temos este mês?
English: How many new customers do we have this month?
```

## Seller & Product Analysis

### Best Products by State
```
Question: Quais produtos são mais vendidos por estado?
English: Which products sell best in each state?
```

### Categories with Highest Negative Reviews
```
Question: Categorias com maior taxa de avaliação negativa
English: Categories with highest negative review rate
```

### Seller Performance
```
Question: Qual é a performance de cada vendedor?
English: What is the performance of each seller?
```

### Products without Sales
```
Question: Quais produtos não foram vendidos este mês?
English: Which products haven't been sold this month?
```

## Testing the API

### Using cURL

```bash
# Test a simple query
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Quais são os 10 produtos mais vendidos?",
    "user_id": "test_user"
  }'

# Get database schema
curl "http://localhost:8000/schema"

# Get example queries
curl "http://localhost:8000/examples?category=sales"

# Health check
curl "http://localhost:8000/health"
```

### Using Python

```python
from agent import ECommerceAgent

agent = ECommerceAgent()

# Simple query
result = agent.query("Quais são os 10 produtos mais vendidos?")
print(result)

# Batch queries
questions = [
    "Quantos pedidos temos?",
    "Qual é a receita total?",
    "Qual é a nota média?"
]
batch_results = agent.batch_query(questions)
```

### Using JavaScript/Fetch

```javascript
const query = "Quais são os 10 produtos mais vendidos?";

fetch("http://localhost:8000/query", {
  method: "POST",
  headers: {
    "Content-Type": "application/json"
  },
  body: JSON.stringify({
    question: query,
    user_id: "web_user"
  })
})
.then(response => response.json())
.then(data => console.log(data))
.catch(error => console.error("Error:", error));
```

## Expected Response Format

```json
{
  "success": true,
  "question": "Quais são os 10 produtos mais vendidos?",
  "query": "SELECT p.nm_produto, COUNT(i.id_item_pedido) as qty FROM dim_produtos p JOIN fat_itens_pedidos i ON p.id_produto = i.id_produto GROUP BY p.id_produto, p.nm_produto ORDER BY qty DESC LIMIT 10;",
  "results": [
    {"nm_produto": "Product A", "qty": 150},
    {"nm_produto": "Product B", "qty": 145},
    ...
  ],
  "row_count": 10,
  "analysis": "The top-selling products are..."
}
```

## Troubleshooting

If a query fails:

1. **Check the error message** - It should indicate what went wrong
2. **Verify the database** - Make sure banco.db exists and is accessible
3. **Check API key** - Ensure GOOGLE_API_KEY is set correctly
4. **Review the generated SQL** - Check if it looks reasonable
5. **Try a simpler question** - Complex questions may need clearer phrasing

## Performance Notes

- First query may take 2-3 seconds (model loading)
- Subsequent queries typically execute in 1-2 seconds
- Large result sets (>1000 rows) may take longer
- Rate limiting is set to 50 requests per minute by default
