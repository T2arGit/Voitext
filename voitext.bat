@echo off
REM Simple launcher for Voitext
REM This batch file activates the virtual environment and runs the application

setlocal enabledelayedexpansion

REM Get script directory
set SCRIPT_DIR=%~dp0

REM Check if venv exists
if exist "%SCRIPT_DIR%venv" (
    call "%SCRIPT_DIR%venv\Scripts\activate.bat"
)

REM Run the application
python "%SCRIPT_DIR%main.py"

REM If main.py fails, show error
if errorlevel 1 (
    echo.
    echo ERROR: Failed to start Voitext
    echo.
    echo Try:
    echo   1. Reinstall dependencies: pip install -r requirements.txt
    echo   2. Check Python version: python --version
    echo   3. Run build.bat to create executable
    echo.
    pause
)
