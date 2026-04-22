# COMO EXECUTAR - PASSO-A-PASSO

## Windows 🪟

### Opção 1: Script Automático (Recomendado)
```batch
setup.bat
```

### Opção 2: Manual
```batch
# 1. Abra PowerShell ou CMD em c:\RocketLabLLM

# 2. Crie ambiente virtual
python -m venv venv

# 3. Ative
venv\Scripts\activate.bat

# 4. Instale dependências
pip install -r requirements.txt

# 5. Configure API key
# Edite .env e adicione sua chave Gemini
# Ou execute no PowerShell:
$env:GOOGLE_API_KEY = "sua-chave-aqui"

# 6. Teste
python test_agent.py

# 7. Inicie a API
python -m uvicorn main:app --reload --port 8000
```

---

## Mac/Linux 🐧

### Opção 1: Script Automático (Recomendado)
```bash
chmod +x setup.sh
./setup.sh
```

### Opção 2: Manual
```bash
# 1. Abra terminal em c/RocketLabLLM

# 2. Crie ambiente virtual
python3 -m venv venv

# 3. Ative
source venv/bin/activate

# 4. Instale dependências
pip install -r requirements.txt

# 5. Configure API key
export GOOGLE_API_KEY="sua-chave-aqui"

# 6. Teste
python test_agent.py

# 7. Inicie a API
python -m uvicorn main:app --reload --port 8000
```

---

## ⚙️ Configuração da Chave Gemini

### 1. Obtenha sua chave em:
https://aistudio.google.com/app/apikeys

### 2. Configure no seu sistema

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

**Ou edite `.env`:**
```
GOOGLE_API_KEY=sua-chave-aqui
```

---

## 🧪 Testando a Instalação

```bash
# Test básico
python test_agent.py

# Test de query específica
python test_agent.py "Quais são os 10 produtos mais vendidos?"

# Ver ajuda
python -c "from agent import ECommerceAgent; help(ECommerceAgent.query)"
```

---

## 🚀 Iniciando a API

```bash
# Terminal 1: Inicie o servidor
python -m uvicorn main:app --reload --port 8000

# Terminal 2: Faça requisições
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "Quantos pedidos temos?"}'

# Ou visite no navegador:
http://localhost:8000/docs
```

---

## 🐳 Docker (Alternativa)

```bash
# Build image
docker build -t agent:latest .

# Run container
docker run -p 8000:8000 \
  -e GOOGLE_API_KEY="sua-chave" \
  -v $(pwd)/banco.db:/app/banco.db \
  agent:latest

# Ou com Docker Compose
docker-compose up -d
```

---

## ✅ Verificar que Tudo Funciona

### 1. Teste de Import
```python
python -c "from agent import ECommerceAgent; print('OK')"
```

### 2. Teste de Database
```python
python -c "import sqlite3; conn = sqlite3.connect('banco.db'); print('OK')"
```

### 3. Teste de API
```bash
curl http://localhost:8000/ping
# Deve retornar: {"pong": true}
```

### 4. Teste de Query
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "Teste"}'
```

---

## 🆘 Troubleshooting

### Python não encontrado
- Instale Python 3.10+ de https://www.python.org
- Certifique-se de adicionar ao PATH

### Erro de API key
- Configure GOOGLE_API_KEY corretamente
- Teste com: `echo $GOOGLE_API_KEY`

### Porta 8000 em uso
```bash
python -m uvicorn main:app --port 8001
```

### Permissão negada (Linux/Mac)
```bash
chmod +x setup.sh
./setup.sh
```

---

## 📍 Próximos Passos

1. ✅ Execute o setup.bat ou setup.sh
2. ✅ Configure sua chave Gemini
3. ✅ Rode `python test_agent.py`
4. ✅ Inicie `python -m uvicorn main:app --reload`
5. ✅ Visite http://localhost:8000/docs
6. ✅ Faça suas primeiras queries!

---

## 📚 Documentação

- `START_HERE.md` - Guia completo
- `QUICKSTART.md` - Setup rápido
- `EXAMPLES.md` - Exemplos de queries
- `INTEGRATION.md` - Como integrar
- `/docs` - API documentation (online quando running)

---

**Pronto para começar? Execute o script de setup e aproveite!** 🚀
