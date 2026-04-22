# Integration Guide

This guide covers how to integrate the E-Commerce Text-to-SQL Agent into your applications.

## Python Integration

### Direct Agent Usage

```python
from agent import ECommerceAgent

# Initialize agent
agent = ECommerceAgent(db_path="./banco.db")

# Single query
result = agent.query("Qual é a receita total por categoria?")

if result['success']:
    print(f"Results: {result['results']}")
    print(f"Analysis: {result['analysis']}")
else:
    print(f"Error: {result['error']}")

# Batch queries
results = agent.batch_query([
    "Top 10 produtos?",
    "Receita total?",
    "Quantos pedidos?"
])
```

### Using the Client Library

```python
from client import AgentClient, query_agent

# Simple query
result = query_agent("Quais são os 10 produtos mais vendidos?")

# Using client with context manager
with AgentClient("http://localhost:8000") as client:
    result = client.query("Qual é a receita total?")
    schema = client.get_schema()
    examples = client.get_examples(category="sales")
    
    batch = client.batch_query([
        "Quantos pedidos?",
        "Qual é a nota média?"
    ])
```

### Async Python

```python
import asyncio
from client import AgentClientAsync

async def main():
    async with AgentClientAsync() as client:
        result = await client.query("Top 10 produtos?")
        print(result)

asyncio.run(main())
```

## Web Integration

### JavaScript/Node.js

```javascript
const fetch = require('node-fetch');

async function queryAgent(question) {
    const response = await fetch('http://localhost:8000/query', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            question: question,
            user_id: 'web_user'
        })
    });
    
    return response.json();
}

// Usage
queryAgent("Quais são os 10 produtos mais vendidos?")
    .then(result => console.log(result))
    .catch(error => console.error(error));
```

### React Component

```jsx
import React, { useState } from 'react';

function QueryComponent() {
    const [question, setQuestion] = useState('');
    const [results, setResults] = useState(null);
    const [loading, setLoading] = useState(false);

    const handleQuery = async () => {
        setLoading(true);
        try {
            const response = await fetch('http://localhost:8000/query', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question })
            });
            const data = await response.json();
            setResults(data);
        } catch (error) {
            console.error('Error:', error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div>
            <textarea 
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder="Ask your question in Portuguese or English..."
            />
            <button onClick={handleQuery} disabled={loading}>
                {loading ? 'Loading...' : 'Query'}
            </button>
            {results && (
                <div>
                    <h3>Results ({results.row_count} rows)</h3>
                    <pre>{JSON.stringify(results.results, null, 2)}</pre>
                    {results.analysis && (
                        <div>
                            <h4>Analysis</h4>
                            <p>{results.analysis}</p>
                        </div>
                    )}
                </div>
            )}
        </div>
    );
}

export default QueryComponent;
```

### Vue.js Component

```vue
<template>
    <div class="query-component">
        <textarea 
            v-model="question"
            placeholder="Ask your question..."
        />
        <button @click="submitQuery" :disabled="loading">
            {{ loading ? 'Loading...' : 'Query' }}
        </button>
        
        <div v-if="results" class="results">
            <h3>Results ({{ results.row_count }} rows)</h3>
            <table v-if="results.results.length">
                <thead>
                    <tr>
                        <th v-for="key in Object.keys(results.results[0])" :key="key">
                            {{ key }}
                        </th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="row in results.results" :key="JSON.stringify(row)">
                        <td v-for="key in Object.keys(row)" :key="key">
                            {{ row[key] }}
                        </td>
                    </tr>
                </tbody>
            </table>
            
            <div v-if="results.analysis" class="analysis">
                <h4>Analysis</h4>
                <p>{{ results.analysis }}</p>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: 'QueryComponent',
    data() {
        return {
            question: '',
            results: null,
            loading: false
        };
    },
    methods: {
        async submitQuery() {
            this.loading = true;
            try {
                const response = await fetch('http://localhost:8000/query', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        question: this.question
                    })
                });
                this.results = await response.json();
            } finally {
                this.loading = false;
            }
        }
    }
};
</script>
```

## Backend Integration

### Flask Integration

```python
from flask import Flask, request, jsonify
from client import AgentClient

app = Flask(__name__)
agent_client = AgentClient("http://localhost:8000")

@app.route('/api/query', methods=['POST'])
def handle_query():
    data = request.json
    question = data.get('question')
    
    try:
        result = agent_client.query(question)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

### Django Integration

```python
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from client import AgentClient

client = AgentClient("http://localhost:8000")

@require_http_methods(["POST"])
def query_view(request):
    import json
    data = json.loads(request.body)
    question = data.get('question')
    
    try:
        result = client.query(question)
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
```

### FastAPI Integration

```python
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from client import AgentClient

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = AgentClient("http://localhost:8000")

@app.post("/api/query")
async def query(question: str):
    try:
        result = client.query(question)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

## Data Visualization

### Using Pandas + Matplotlib

```python
import pandas as pd
from agent import ECommerceAgent
import matplotlib.pyplot as plt

agent = ECommerceAgent()

# Query top products
result = agent.query("Quais são os 10 produtos mais vendidos?")

# Convert to DataFrame
df = pd.DataFrame(result['results'])

# Create visualization
plt.figure(figsize=(10, 6))
plt.bar(df['nm_produto'], df['qty'])
plt.title('Top 10 Produtos Mais Vendidos')
plt.xlabel('Produto')
plt.ylabel('Quantidade Vendida')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
```

### Using Plotly

```python
import plotly.express as px
from agent import ECommerceAgent

agent = ECommerceAgent()
result = agent.query("Receita por categoria")

# Create interactive chart
fig = px.bar(
    result['results'],
    x='nm_categoria',
    y='revenue',
    title='Receita por Categoria',
    labels={'nm_categoria': 'Categoria', 'revenue': 'Receita'}
)
fig.show()
```

## Error Handling

### Common Errors and Solutions

```python
from client import AgentClient
import requests

def safe_query(question, base_url="http://localhost:8000"):
    client = AgentClient(base_url)
    
    try:
        result = client.query(question)
        
        if not result['success']:
            print(f"Query error: {result['error']}")
            return None
        
        return result
    
    except requests.exceptions.ConnectionError:
        print(f"Cannot connect to agent at {base_url}")
        print("Make sure the API is running: python -m uvicorn main:app")
        return None
    
    except requests.exceptions.Timeout:
        print("Request timeout")
        return None
    
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None
    
    finally:
        client.close()

# Usage
result = safe_query("Quantos pedidos temos?")
if result:
    print(result['results'])
```

## Performance Optimization

### Caching Results

```python
from functools import lru_cache
from client import AgentClient

class CachedAgentClient:
    def __init__(self, base_url="http://localhost:8000"):
        self.client = AgentClient(base_url)
    
    @lru_cache(maxsize=100)
    def query(self, question):
        result = self.client.query(question)
        # Cache successful queries
        if result['success']:
            return tuple(result['results'])
        return None

# Usage
cached_client = CachedAgentClient()
result1 = cached_client.query("Top 10 produtos")
result2 = cached_client.query("Top 10 produtos")  # Returns from cache
```

### Batch Processing

```python
from client import AgentClient

client = AgentClient()

questions = [
    "Quantos pedidos?",
    "Qual é a receita total?",
    "Nota média?"
]

# Process in batch
batch_result = client.batch_query(questions)

for result in batch_result['results']:
    print(f"Q: {result['question']}")
    print(f"A: {result['row_count']} rows")
```

## Security Considerations

### API Key Protection

```python
import os
from dotenv import load_dotenv

# Load from environment
load_dotenv()
api_url = os.getenv("AGENT_API_URL", "http://localhost:8000")

# Never hardcode credentials
client = AgentClient(api_url)
```

### Request Validation

```python
def validate_question(question: str) -> bool:
    """Validate user question before sending"""
    
    # Check length
    if len(question) > 500:
        return False
    
    # Check for suspicious patterns
    dangerous = ['DROP', 'DELETE', 'INSERT', '--', '/*']
    if any(keyword in question.upper() for keyword in dangerous):
        return False
    
    return True

question = input("Ask a question: ")
if validate_question(question):
    result = client.query(question)
else:
    print("Invalid question")
```

## Monitoring and Logging

```python
import logging
from client import AgentClient

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MonitoredAgentClient(AgentClient):
    def query(self, question, user_id="unknown"):
        logger.info(f"Query from {user_id}: {question}")
        
        try:
            result = super().query(question, user_id)
            logger.info(f"Query successful: {result['row_count']} rows")
            return result
        except Exception as e:
            logger.error(f"Query failed: {e}")
            raise

# Usage
client = MonitoredAgentClient()
result = client.query("Top 10 produtos", user_id="user123")
```
