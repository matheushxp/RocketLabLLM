#!/usr/bin/env python3
"""
E-Commerce Text-to-SQL Agent - Automated Startup Script
Run with: python start.py
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_header():
    print("\n" + "="*70)
    print("  E-COMMERCE TEXT-TO-SQL AGENT - STARTUP")
    print("="*70 + "\n")

def check_python():
    """Check Python version"""
    print("✓ Checking Python installation...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print(f"✗ Python 3.10+ required, found {version.major}.{version.minor}")
        return False
    print(f"  Python {version.major}.{version.minor}.{version.micro} OK\n")
    return True

def check_database():
    """Check if banco.db exists"""
    print("✓ Checking database...")
    if not Path("banco.db").exists():
        print("✗ banco.db not found!")
        print("  Please ensure banco.db is in the project root\n")
        return False
    size = Path("banco.db").stat().st_size / 1024 / 1024
    print(f"  banco.db found ({size:.1f} MB)\n")
    return True

def check_env():
    """Check environment variables"""
    print("✓ Checking environment...")
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("  ⚠ GOOGLE_API_KEY not set")
        print("  Visit: https://aistudio.google.com/app/apikeys")
        print("  Then set: export GOOGLE_API_KEY='your-key'\n")
        response = input("  Continue anyway? (y/n): ").lower()
        if response != 'y':
            return False
    else:
        print(f"  GOOGLE_API_KEY: {api_key[:10]}...\n")
    return True

def test_agent():
    """Test agent with sample query"""
    print("✓ Testing agent...")
    try:
        from agent import ECommerceAgent
        agent = ECommerceAgent()
        print("  Agent initialized successfully!\n")
        
        # Quick test
        print("  Running test query: 'Quantos pedidos temos?'")
        result = agent.query("Quantos pedidos temos?")
        if result['success']:
            print(f"  ✓ Query successful! ({result['row_count']} rows)\n")
            return True
        else:
            print(f"  ✗ Query failed: {result['error']}\n")
            return False
    except Exception as e:
        print(f"  ✗ Error: {e}\n")
        return False

def install_dependencies():
    """Install Python dependencies"""
    print("✓ Checking dependencies...")
    try:
        import fastapi
        import google.generativeai
        print("  All dependencies installed\n")
        return True
    except ImportError:
        print("  Installing dependencies...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("  Dependencies installed\n")
        return True

def start_api():
    """Start the FastAPI server"""
    print("✓ Starting FastAPI server...")
    print("  Listening on: http://localhost:8000")
    print("  API Docs: http://localhost:8000/docs\n")
    print("="*70)
    print("  Press CTRL+C to stop\n")
    
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--reload", 
            "--port", "8000"
        ])
    except KeyboardInterrupt:
        print("\n\nShutdown requested. Goodbye! 👋\n")
        sys.exit(0)

def start_jupyter():
    """Start Jupyter notebook"""
    print("✓ Starting Jupyter Notebook...")
    try:
        subprocess.run(["jupyter", "notebook", "notebook.ipynb"])
    except Exception as e:
        print(f"✗ Error: {e}")
        print("  Install with: pip install jupyter\n")

def main():
    """Main startup flow"""
    os.chdir(Path(__file__).parent)
    
    print_header()
    
    # Checks
    if not check_python():
        return False
    
    if not check_database():
        return False
    
    if not install_dependencies():
        return False
    
    if not check_env():
        return False
    
    # Menu
    print("What would you like to do?\n")
    print("1. Start FastAPI server (REST API)")
    print("2. Run test suite")
    print("3. Open Jupyter Notebook")
    print("4. Run custom query")
    print("5. Exit\n")
    
    choice = input("Select option (1-5): ").strip()
    
    if choice == "1":
        start_api()
    elif choice == "2":
        print("\nRunning tests...\n")
        subprocess.run([sys.executable, "test_agent.py"])
    elif choice == "3":
        start_jupyter()
    elif choice == "4":
        query = input("\nEnter your question (Portuguese or English): ").strip()
        if query:
            result = subprocess.run([sys.executable, "test_agent.py", query])
    elif choice == "5":
        print("Goodbye! 👋\n")
    else:
        print("Invalid option\n")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
