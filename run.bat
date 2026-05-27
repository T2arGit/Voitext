@echo off
REM Quick Start script for Windows
REM This script sets up and runs Voitext

setlocal enabledelayedexpansion

echo.
echo ========================================
echo Voitext - Voice Input Application
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/4] Python found:
python --version

REM Create virtual environment if not exists
if not exist venv (
    echo [2/4] Creating virtual environment...
    python -m venv venv
) else (
    echo [2/4] Virtual environment already exists
)

REM Activate virtual environment
echo [3/4] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/Update dependencies
echo [4/4] Installing dependencies...
pip install -q -r requirements.txt

echo.
echo ========================================
echo Starting Voitext...
echo ========================================
echo.

python main.py

pause
