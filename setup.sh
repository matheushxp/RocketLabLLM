#!/bin/bash
# Setup script for E-Commerce Text-to-SQL Agent
# Linux/Mac Bash Script

echo ""
echo "============================================================"
echo "E-Commerce Text-to-SQL Agent - Setup"
echo "============================================================"
echo ""

# Check Python
echo "[1/5] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.10+ from https://www.python.org"
    exit 1
fi
python3 --version

# Create virtual environment
echo ""
echo "[2/5] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists. Skipping..."
else
    python3 -m venv venv
    echo "Virtual environment created."
fi

# Activate virtual environment
echo ""
echo "[3/5] Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "[4/5] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

# Configuration
echo ""
echo "[5/5] Configuration..."
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo ""
    echo "[IMPORTANT] Edit .env and add your GOOGLE_API_KEY"
    echo "Get your API key from: https://aistudio.google.com/app/apikeys"
fi

echo ""
echo "============================================================"
echo "Setup Complete!"
echo "============================================================"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your GOOGLE_API_KEY"
echo "2. Run: python test_agent.py (to test)"
echo "3. Run: python -m uvicorn main:app --reload (to start API)"
echo "4. Visit: http://localhost:8000/docs (API documentation)"
echo ""
