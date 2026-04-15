@echo off
REM Norvo Lead Scraper - Windows Batch Launcher

setlocal enabledelayedexpansion

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8+
    exit /b 1
)

REM Check virtual environment
if not exist venv (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Check requirements
pip show anthropic >nul 2>&1
if errorlevel 1 (
    echo 📥 Installing dependencies...
    pip install -r requirements.txt -q
)

REM Check .env
if not exist .env (
    echo ⚠️  .env not found. Creating template...
    (
        echo ANTHROPIC_API_KEY=your-api-key-here
    ) > .env
    echo 📝 Edit .env and add your ANTHROPIC_API_KEY
    timeout /t 3
)

REM Run agent
python run.py %*

pause
