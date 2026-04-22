# Deployment Guide

This guide covers different ways to deploy and run the E-Commerce Text-to-SQL Agent.

## Local Development

### Prerequisites
- Python 3.10 or higher
- SQLite3 (included with Python)
- Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikeys)

### Quick Start

1. **Clone and setup**
```bash
git clone https://github.com/yourusername/ecommerce-text-to-sql-agent.git
cd ecommerce-text-to-sql-agent
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Configure environment**
```bash
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY
export GOOGLE_API_KEY="your-key-here"
```

3. **Verify database**
- Ensure banco.db is in the project root
- Test: `python test_agent.py`

4. **Run API**
```bash
python -m uvicorn main:app --reload --port 8000
```

5. **Access documentation**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Docker Deployment

### Build Docker Image

```bash
docker build -t ecommerce-text-to-sql:latest .
```

### Run Container

```bash
docker run -p 8000:8000 \
  -e GOOGLE_API_KEY="your-api-key" \
  -v $(pwd)/banco.db:/app/banco.db \
  ecommerce-text-to-sql:latest
```

### Docker Compose

```bash
docker-compose up -d
```

## Production Deployment

### Using Gunicorn + Uvicorn

```bash
pip install gunicorn

gunicorn main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --access-logfile - \
  --error-logfile -
```

### Using Supervisor

Create `/etc/supervisor/conf.d/ecommerce-agent.conf`:

```ini
[program:ecommerce-agent]
directory=/home/user/ecommerce-text-to-sql-agent
command=/home/user/ecommerce-text-to-sql-agent/venv/bin/gunicorn main:app \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 127.0.0.1:8000
environment=GOOGLE_API_KEY="your-key",ENVIRONMENT="production"
autostart=true
autorestart=true
user=www-data
```

### Using Systemd

Create `/etc/systemd/system/ecommerce-agent.service`:

```ini
[Unit]
Description=E-Commerce Text-to-SQL Agent
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/home/user/ecommerce-text-to-sql-agent
Environment="GOOGLE_API_KEY=your-key"
Environment="ENVIRONMENT=production"
ExecStart=/home/user/ecommerce-text-to-sql-agent/venv/bin/gunicorn \
    main:app \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 127.0.0.1:8000

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable ecommerce-agent
sudo systemctl start ecommerce-agent
```

## Cloud Deployment

### Google Cloud Run

```bash
gcloud run deploy ecommerce-agent \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GOOGLE_API_KEY="your-key"
```

### AWS Lambda (with container)

```bash
# Build container for Lambda
docker build -t ecommerce-agent:latest \
  --build-arg FUNCTION_DIR="/home/app/" \
  -f Dockerfile.lambda \
  .

# Push to ECR
aws ecr get-login-password | docker login --username AWS --password-stdin <aws-account>.dkr.ecr.<region>.amazonaws.com
docker tag ecommerce-agent:latest <aws-account>.dkr.ecr.<region>.amazonaws.com/ecommerce-agent:latest
docker push <aws-account>.dkr.ecr.<region>.amazonaws.com/ecommerce-agent:latest
```

### Heroku

```bash
# Create app
heroku create ecommerce-agent

# Set environment variable
heroku config:set GOOGLE_API_KEY="your-key"

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

## Database Management

### Backup Database

```bash
cp banco.db banco.db.backup
```

### Remote Database

For production, consider using a remote database:

```python
# In database.py
import psycopg2  # For PostgreSQL

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)
```

## Monitoring

### Logging

Set log level via environment variable:
```bash
export LOG_LEVEL=DEBUG
```

Check logs:
```bash
tail -f ecommerce-agent.log
```

### Health Checks

```bash
# Simple health check
curl http://localhost:8000/health

# Include in production monitoring
curl -f http://localhost:8000/ping || exit 1
```

### Metrics

Consider adding Prometheus metrics:

```python
from prometheus_client import Counter, Histogram

query_counter = Counter('queries_total', 'Total queries processed')
query_latency = Histogram('query_latency_seconds', 'Query latency')
```

## Load Balancing

### Nginx Configuration

```nginx
upstream api_backend {
    server 127.0.0.1:8000;
    server 127.0.0.1:8001;
    server 127.0.0.1:8002;
}

server {
    listen 80;
    server_name api.example.com;

    location / {
        proxy_pass http://api_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /health {
        access_log off;
        proxy_pass http://api_backend;
    }
}
```

## Security Considerations

1. **API Keys**
   - Never commit secrets to version control
   - Use environment variables or secret management services
   - Rotate keys regularly

2. **HTTPS/TLS**
   - Always use HTTPS in production
   - Use Let's Encrypt for free SSL certificates

3. **Rate Limiting**
   - Configure rate limiting per user/IP
   - Monitor for suspicious patterns

4. **Database Access**
   - Use read-only database accounts
   - Restrict network access

5. **Query Validation**
   - Review generated queries for malicious patterns
   - Log all queries for audit purposes

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000

# Kill process
kill -9 <PID>
```

### Database Connection Issues
```bash
# Verify database exists
ls -lh banco.db

# Test connection
python -c "import sqlite3; conn = sqlite3.connect('banco.db'); print('OK')"
```

### API Key Errors
```bash
# Verify key is set
echo $GOOGLE_API_KEY

# Test API
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "test"}'
```

## Backup and Recovery

### Automated Backups

```bash
#!/bin/bash
# backup.sh
BACKUP_DIR="/backups/ecommerce-agent"
DB_FILE="/app/banco.db"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
cp $DB_FILE "$BACKUP_DIR/banco_$TIMESTAMP.db"

# Keep only last 7 backups
find $BACKUP_DIR -name "banco_*.db" -mtime +7 -delete
```

Add to crontab:
```
0 2 * * * /home/user/ecommerce-agent/backup.sh
```

### Database Recovery

```bash
# Restore from backup
cp banco.db.backup banco.db

# Restart application
systemctl restart ecommerce-agent
```
