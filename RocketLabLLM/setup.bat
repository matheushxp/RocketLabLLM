@echo off
REM Setup script for E-Commerce Text-to-SQL Agent
REM Windows Batch Script

echo.
echo ============================================================
echo E-Commerce Text-to-SQL Agent - Setup
echo ============================================================
echo.

REM Check Python
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.10+ from https://www.python.org
    pause
    exit /b 1
)
python --version

REM Create virtual environment
echo.
echo [2/5] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists. Skipping...
) else (
    python -m venv venv
    echo Virtual environment created.
)

REM Activate virtual environment
echo.
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo.
echo [4/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Configuration
echo.
echo [5/5] Configuration...
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
    echo.
    echo [IMPORTANT] Edit .env and add your GOOGLE_API_KEY
    echo Get your API key from: https://aistudio.google.com/app/apikeys
)

echo.
echo ============================================================
echo Setup Complete!
echo ============================================================
echo.
echo Next steps:
echo 1. Edit .env file and add your GOOGLE_API_KEY
echo 2. Run: python test_agent.py (to test)
echo 3. Run: python -m uvicorn main:app --reload (to start API)
echo 4. Visit: http://localhost:8000/docs (API documentation)
echo.
pause
