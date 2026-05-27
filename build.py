#!/usr/bin/env python3
"""
Build script to create Voitext executable using PyInstaller
Usage: python build.py
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd, description=""):
    """Run shell command and report results"""
    if description:
        print(f"\n{description}...", end=" ", flush=True)
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        if description:
            print("✓")
        return True
    else:
        if description:
            print("✗")
        print(result.stderr)
        return False

def check_pyinstaller():
    """Check if PyInstaller is installed"""
    result = subprocess.run(
        [sys.executable, "-m", "pip", "show", "pyinstaller"],
        capture_output=True,
        text=True
    )
    return result.returncode == 0

def install_pyinstaller():
    """Install PyInstaller in virtual environment"""
    print("Installing PyInstaller...", end=" ", flush=True)
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "-q", "--upgrade", "pyinstaller"],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("✓")
        return True
    else:
        print("✗")
        print(result.stderr)
        return False

def build_executable():
    """Build executable using PyInstaller"""
    
    project_root = Path(__file__).parent
    
    # PyInstaller arguments - use python -m PyInstaller to ensure correct path
    args = [
        sys.executable, "-m", "PyInstaller",
        "--name", "Voitext",
        "--onefile",
        "--windowed",
        "--add-data", f"{project_root}/voitext_config.json:.",
        "--hidden-import=PyQt6",
        "--hidden-import=speech_recognition",
        "--hidden-import=pynput",
        "--hidden-import=pyaudio",
        str(project_root / "main.py")
    ]
    
    print("Building executable...", end=" ", flush=True)
    result = subprocess.run(args, capture_output=True, text=True, cwd=str(project_root))
    
    if result.returncode == 0:
        print("✓")
        return True
    else:
        print("✗")
        print(result.stderr)
        return False

def main():
    """Main build process"""
    
    print("\n" + "="*50)
    print("Voitext - Build Executable")
    print("="*50 + "\n")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("ERROR: Python 3.8+ required")
        print(f"Current version: {sys.version}")
        return False
    
    # Check PyInstaller
    if not check_pyinstaller():
        print("[1/3] PyInstaller not found")
        if not install_pyinstaller():
            return False
    else:
        print("[1/3] PyInstaller found ✓")
    
    # Check dependencies
    print("[2/3] Checking dependencies...", end=" ", flush=True)
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("✓")
    else:
        print("✗")
        print("Warning: Some dependencies may not be installed")
    
    # Build executable
    print("[3/3]", end=" ")
    if not build_executable():
        return False
    
    # Success message
    print("\n" + "="*50)
    print("Build Complete!")
    print("="*50 + "\n")
    
    exe_path = Path(__file__).parent / "dist" / "Voitext.exe"
    if exe_path.exists():
        print(f"✓ Executable created: {exe_path}")
        print(f"  Size: {exe_path.stat().st_size / 1024 / 1024:.1f} MB")
        print("\nYou can now:")
        print(f"  1. Run: {exe_path}")
        print(f"  2. Create shortcut to: {exe_path}")
        print(f"  3. Copy to Program Files for installation")
    else:
        print("ERROR: Executable not found")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
