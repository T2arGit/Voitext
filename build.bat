@echo off
REM Build Voitext executable (.exe) for Windows
REM This script uses PyInstaller to create a standalone executable

setlocal enabledelayedexpansion

echo.
echo ========================================
echo Voitext - Building Executable
echo ========================================
echo.

REM Check if PyInstaller is installed
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo [1/4] Installing PyInstaller...
    pip install -q pyinstaller
) else (
    echo [1/4] PyInstaller already installed
)

REM Activate virtual environment if exists
if exist venv (
    echo [2/4] Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo [2/4] Virtual environment not found, creating...
    python -m venv venv
    call venv\Scripts\activate.bat
)

REM Install/upgrade PyInstaller in venv
echo [2.5/4] Ensuring PyInstaller is installed...
pip install -q --upgrade pyinstaller

REM Build executable using python module
echo [3/4] Building executable...
python -m PyInstaller ^
    --name "Voitext" ^
    --onefile ^
    --windowed ^
    --add-data "voitext_config.json:." ^
    --hidden-import=PyQt6 ^
    --hidden-import=PyQt6.QtCore ^
    --hidden-import=PyQt6.QtGui ^
    --hidden-import=PyQt6.QtWidgets ^
    --hidden-import=PyQt6.sip ^
    --hidden-import=speech_recognition ^
    --hidden-import=pynput ^
    --hidden-import=pynput.keyboard ^
    --hidden-import=pynput.mouse ^
    --hidden-import=pyaudio ^
    --collect-all=PyQt6 ^
    --distpath dist ^
    --workpath build ^
    main.py

if errorlevel 1 (
    echo.
    echo ERROR: Failed to build executable
    echo.
    echo Possible solutions:
    echo - Ensure all dependencies are installed: pip install -r requirements.txt
    echo - Check Python version: python --version (need 3.8+)
    echo - Try: pip install --upgrade pyinstaller
    pause
    exit /b 1
)

echo [4/4] Build complete!
echo.
echo ========================================
echo Build Results
echo ========================================
echo.
echo Executable location:
echo   dist\Voitext.exe
echo.
echo You can now:
echo 1. Create a shortcut to dist\Voitext.exe
echo 2. Place it on Desktop or Start Menu
echo 3. Run with: dist\Voitext.exe
echo.
echo Optional: Copy dist\Voitext.exe to:
echo   C:\Program Files\Voitext\Voitext.exe
echo Then add to PATH for command-line access
echo.
pause
