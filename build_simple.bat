@echo off
REM Voitext - Simple Build Script
REM This script builds the executable without issues

setlocal enabledelayedexpansion

echo.
echo ========================================
echo Voitext - Building Executable
echo ========================================
echo.

REM Get current directory
cd /d "%~dp0"

REM Step 1: Check Python
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)
echo Python found ✓

REM Step 2: Create/activate virtual environment
echo [2/5] Virtual environment setup...
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)
call venv\Scripts\activate.bat
echo Virtual environment ready ✓

REM Step 3: Install dependencies
echo [3/5] Installing dependencies...
pip install -q -r requirements.txt 2>nul
echo Dependencies installed ✓

REM Step 4: Install/update PyInstaller
echo [4/5] Installing PyInstaller...
pip install -q --upgrade pyinstaller >nul 2>&1
if errorlevel 1 (
    echo WARNING: PyInstaller installation had issues, trying again...
    pip install --upgrade pyinstaller
)
echo PyInstaller ready ✓

REM Step 5: Build executable
echo [5/5] Building executable...
echo.

REM Use python -m to ensure correct PyInstaller path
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
    --hidden-import=re ^
    --hidden-import=json ^
    --hidden-import=threading ^
    --distpath dist ^
    --workpath build ^
    --collect-all=PyQt6 ^
    main.py

if errorlevel 1 (
    echo.
    echo ERROR: Build failed
    echo.
    echo Troubleshooting:
    echo 1. Make sure you are in the Voitext folder
    echo 2. Try: pip install --upgrade pyinstaller
    echo 3. Try: pip install -r requirements.txt
    echo 4. Check: python --version (need 3.8+)
    echo 5. Try Python script: python build.py
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo ✓ Build Complete!
echo ========================================
echo.
echo Executable location:
echo   %CD%\dist\Voitext.exe
echo.
echo File size:
for %%A in (dist\Voitext.exe) do echo   %%~zA bytes
echo.
echo Next steps:
echo 1. Run: dist\Voitext.exe
echo 2. Or create shortcut on Desktop
echo 3. Or share with others
echo.
echo Optional cleanup (removes build files):
echo   rmdir /s /q build
echo.
pause
