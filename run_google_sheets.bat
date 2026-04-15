@echo off
REM Norvo Lead Scraper - Google Sheets Edition
REM This script handles setup and runs with Google Sheets export

setlocal enabledelayedexpansion

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8+
    exit /b 1
)

REM Check credentials
if not exist credentials.json (
    echo ❌ credentials.json not found!
    echo.
    echo Follow these steps:
    echo 1. Read GOOGLE_SETUP.md
    echo 2. Get credentials from Google Cloud
    echo 3. Save as credentials.json in this folder
    echo.
    pause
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
pip show gspread >nul 2>&1
if errorlevel 1 (
    echo 📥 Installing dependencies...
    pip install -r requirements.txt -q
)

REM Check .env
if not exist .env (
    echo ❌ .env not found!
    echo.
    echo 1. Edit .env with your Anthropic API key
    echo 2. Run this script again
    echo.
    (
        echo ANTHROPIC_API_KEY=your-api-key-here
    ) > .env
    echo 📝 Created .env template
    pause
    exit /b 1
)

REM Run with Google Sheets
python run.py --google-sheets %*

pause
