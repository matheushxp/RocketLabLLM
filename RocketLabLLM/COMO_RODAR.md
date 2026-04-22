# 🚀 COMO RODAR O AGENT

## OPÇÃO 1: Script Interativo (MAIS FÁCIL) ⭐

### Windows
```batch
python start.py
```

### Mac/Linux
```bash
python3 start.py
```

**O script vai:**
1. ✓ Verificar Python
2. ✓ Verificar banco.db
3. ✓ Instalar dependências
4. ✓ Verificar Gemini API key
5. ✓ Testar o agent
6. ✓ Mostrar menu de opções

---

## OPÇÃO 2: Rodar a API REST Direto

### Windows
```bash
python -m uvicorn main:app --reload --port 8000
```

### Mac/Linux
```bash
python3 -m uvicorn main:app --reload --port 8000
```

**Então acesse:**
- 🌐 Documentação: http://localhost:8000/docs
- 🌐 ReDoc: http://localhost:8000/redoc
- 🌐 API: http://localhost:8000

---

## OPÇÃO 3: Rodar Testes

### Windows
```bash
python test_agent.py
```

### Mac/Linux  
```bash
python3 test_agent.py
```

**Vai testar:**
- Top 10 produtos
- Receita por categoria
- Pedidos por status
- Avaliações médias
- Estados com mais pedidos

---

## OPÇÃO 4: Rodar Query Específica

### Windows
```bash
python test_agent.py "Quais são os 10 produtos mais vendidos?"
```

### Mac/Linux
```bash
python3 test_agent.py "Quais são os 10 produtos mais vendidos?"
```

---

## OPÇÃO 5: Jupyter Notebook

### Windows
```bash
jupyter notebook notebook.ipynb
```

### Mac/Linux
```bash
jupyter notebook notebook.ipynb
```

**Abrirá no navegador com queries interativas**

---

## ⚠️ ANTES DE RODAR

### 1. Configure a Chave Gemini

**Windows (PowerShell):**
```powershell
$env:GOOGLE_API_KEY = "sua-chave-aqui"
```

**Windows (CMD):**
```batch
set GOOGLE_API_KEY=sua-chave-aqui
```

**Mac/Linux:**
```bash
export GOOGLE_API_KEY="sua-chave-aqui"
```

**Obtenha sua chave em:**
https://aistudio.google.com/app/apikeys

### 2. Instale dependências (primeira vez)

```bash
pip install -r requirements.txt
```

### 3. Verifique banco.db

```bash
ls -lh banco.db
```

Deve mostrar um arquivo de alguns MB

---

## 🧪 Testando Tudo

### Test 1: Verificar Python
```bash
python --version
```
Deve mostrar Python 3.10+

### Test 2: Verificar dependências
```bash
python -c "import fastapi; import google.generativeai; print('OK')"
```

### Test 3: Verificar banco de dados
```bash
python -c "import sqlite3; conn = sqlite3.connect('banco.db'); print('OK')"
```

### Test 4: Executar suite completa
```bash
python test_agent.py
```

---

## 📡 Usando a API (Exemplos)

### Curl - Query simples
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "Quais são os 10 produtos mais vendidos?"}'
```

### Curl - Batch de queries
```bash
curl -X POST "http://localhost:8000/batch-query" \
  -H "Content-Type: application/json" \
  -d '{
    "questions": [
      "Quantos pedidos temos?",
      "Qual é a receita total?",
      "Qual é a nota média?"
    ]
  }'
```

### Curl - Ver schema
```bash
curl http://localhost:8000/schema
```

### Curl - Ver exemplos
```bash
curl "http://localhost:8000/examples?category=sales"
```

### Python - Usar o cliente
```python
from client import AgentClient

with AgentClient("http://localhost:8000") as client:
    result = client.query("Quantos pedidos?")
    print(result['results'])
```

---

## 🐳 Docker (Alternativa)

### Build
```bash
docker build -t agent:latest .
```

### Run
```bash
docker run -p 8000:8000 \
  -e GOOGLE_API_KEY="sua-chave" \
  -v $(pwd)/banco.db:/app/banco.db \
  agent:latest
```

### Docker Compose
```bash
docker-compose up -d
```

---

## 🆘 Se algo der erro

### Python não encontrado
```bash
# Instale de: https://www.python.org
# Ou use: python3 em vez de python (Mac/Linux)
```

### Módulos não encontrados
```bash
pip install -r requirements.txt --upgrade
```

### Porta 8000 em uso
```bash
python -m uvicorn main:app --port 8001
```

### API key inválida
```bash
# Gere nova em: https://aistudio.google.com/app/apikeys
# Configure corretamente com export/set
```

### banco.db não encontrado
```bash
# Certifique-se que está em c:\RocketLabLLM
ls -lh banco.db
```

---

## ✅ Fluxo Recomendado

1. **Primeira execução:**
   ```bash
   python start.py
   ```
   Escolha opção 1 para iniciar a API

2. **Outra aba/terminal - teste:**
   ```bash
   python test_agent.py
   ```

3. **Navegador:**
   ```
   http://localhost:8000/docs
   ```

4. **Use a documentação interativa para fazer queries**

---

## 🎯 Comandos Rápidos

| Tarefa | Comando |
|--------|---------|
| **Menu interativo** | `python start.py` |
| **Rodar API** | `python -m uvicorn main:app --reload` |
| **Testar tudo** | `python test_agent.py` |
| **Jupyter** | `jupyter notebook notebook.ipynb` |
| **Health check** | `curl http://localhost:8000/health` |
| **Docs** | `curl http://localhost:8000/docs` |

---

## 🚀 Pronto!

Execute agora:

```bash
python start.py
```

E siga o menu! 🎉
