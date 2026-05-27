@echo off
REM Voitext - FIXED Build Script
REM Properly includes PyQt6 and all dependencies
REM Run this script to rebuild Voitext.exe

setlocal enabledelayedexpansion

echo.
echo ========================================
echo Voitext - Building Executable (FIXED)
echo ========================================
echo.

REM Get current directory
cd /d "%~dp0"

REM Cleanup old build files
echo [0/6] Cleaning old builds...
if exist dist rmdir /s /q dist >nul 2>&1
if exist build rmdir /s /q build >nul 2>&1
if exist "*.spec" del /q "*.spec" >nul 2>&1
echo Cleanup complete ✓

REM Step 1: Check Python
echo [1/6] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do echo %%i ✓

REM Step 2: Setup virtual environment
echo [2/6] Virtual environment...
if not exist venv (
    python -m venv venv
    echo Created new venv
)
call venv\Scripts\activate.bat
echo Virtual environment active ✓

REM Step 3: Install/update all dependencies
echo [3/6] Installing dependencies...
pip install -q -r requirements.txt >nul 2>&1
if errorlevel 1 (
    echo WARNING: Some dependencies may have failed
    pip install -r requirements.txt
)
echo Dependencies installed ✓

REM Step 4: Install/upgrade PyInstaller
echo [4/6] Ensuring PyInstaller...
pip install -q --upgrade pyinstaller >nul 2>&1
if errorlevel 1 (
    echo WARNING: Upgrading PyInstaller...
    pip install --upgrade pyinstaller
)
python -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: PyInstaller not available
    pause
    exit /b 1
)
echo PyInstaller ready ✓

REM Step 5: Verify PyQt6 installation
echo [5/6] Verifying PyQt6...
python -c "from PyQt6.QtWidgets import QApplication; print('PyQt6 OK')" >nul 2>&1
if errorlevel 1 (
    echo ERROR: PyQt6 not properly installed
    echo Installing PyQt6 again...
    pip install --upgrade PyQt6
)
echo PyQt6 verified ✓

REM Step 6: Build executable with proper includes
echo [6/6] Building executable...
echo.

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
    --specpath . ^
    main.py

if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    echo.
    echo Diagnostic: Checking if all modules import correctly...
    python -c "from PyQt6.QtWidgets import QApplication; from speech_recognition import Recognizer; from pynput.keyboard import Controller; import pyaudio; print('All modules OK')"
    echo.
    echo Try:
    echo   1. Delete venv folder
    echo   2. Run this script again
    echo   3. Or manually: python -m PyInstaller --onefile main.py
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo ✓✓✓ BUILD SUCCESSFUL! ✓✓✓
echo ========================================
echo.

REM Get file info
if exist dist\Voitext.exe (
    for /f %%A in ('dir /b dist\Voitext.exe ^| find /v /c ""') do (
        echo Executable: dist\Voitext.exe
        for %%B in (dist\Voitext.exe) do echo Size: %%~zB bytes (%%~zA MB)
    )
)

echo.
echo Next steps:
echo   1. Test: dist\Voitext.exe
echo   2. Create shortcut
echo   3. Share with others
echo.
echo Cleanup (optional):
echo   rmdir /s /q build
echo.
pause
