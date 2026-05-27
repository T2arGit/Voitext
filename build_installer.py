"""
Build script for Voitext — creates a standalone Windows installer.

Usage:
    python build_installer.py

Steps:
    1. Generates the app icon (.ico)
    2. Builds the .exe with PyInstaller (--onefile --windowed)
    3. Creates an InnoSetup script (.iss) for the installer
    4. Runs InnoSetup compiler if available

Requirements:
    pip install pyinstaller pillow
    (optional) InnoSetup 6 — https://jrsoftware.org/isdl.php
"""

import subprocess
import sys
import shutil
from pathlib import Path

# Force UTF-8 output to prevent Windows console encoding crashes
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='backslashreplace')

ROOT = Path(__file__).parent
DIST = ROOT / 'dist'
BUILD = ROOT / 'build'
VENV_PYTHON = ROOT / 'venv' / 'Scripts' / 'python.exe'
VENV_PYINSTALLER = ROOT / 'venv' / 'Scripts' / 'pyinstaller.exe'

APP_NAME = 'Voitext'
APP_VERSION = '2.0.0'
APP_PUBLISHER = 'Voitext'
APP_EXE = 'Voitext.exe'
APP_DESCRIPTION = 'Голосовой ввод текста — говори, а текст появится в любом поле'


def step(msg):
    print(f'\n{"═" * 60}')
    print(f'  {msg}')
    print(f'{"═" * 60}\n')


def generate_icon():
    step('1. Генерация иконки')
    subprocess.run([str(VENV_PYTHON), str(ROOT / 'generate_icon.py')], check=True)
    ico = ROOT / 'voitext.ico'
    if ico.exists():
        print(f'  ✓ {ico}')
    else:
        print('  ⚠ ICO не создан (нужен Pillow), используем PNG')


def build_exe():
    step('2. Сборка EXE (PyInstaller)')

    ico_arg = []
    ico = ROOT / 'voitext.ico'
    if ico.exists():
        ico_arg = [f'--icon={ico}']

    cmd = [
        str(VENV_PYINSTALLER),
        '--noconfirm',
        '--onefile',
        '--windowed',
        f'--name={APP_NAME}',
        *ico_arg,
        '--add-data', f'{ROOT / "text_processor.py"};.',
        '--hidden-import=speech_recognition',
        '--hidden-import=keyboard',
        '--hidden-import=pyperclip',
        '--hidden-import=pyaudio',
        '--collect-all=speech_recognition',
        str(ROOT / 'main.py'),
    ]

    print(f'  Команда: {" ".join(cmd)}\n')
    subprocess.run(cmd, check=True)

    exe = DIST / APP_EXE
    if exe.exists():
        size_mb = exe.stat().st_size / (1024 * 1024)
        print(f'\n  ✓ {exe} ({size_mb:.1f} MB)')
    else:
        print('  ✗ EXE не найден!')
        sys.exit(1)


def build_custom_setup():
    step('3. Сборка кастомного Установщика (PyQt6 Setup)')

    ico_arg = []
    ico = ROOT / 'voitext.ico'
    if ico.exists():
        ico_arg = [f'--icon={ico}']

    cmd = [
        str(VENV_PYINSTALLER),
        '--noconfirm',
        '--onefile',
        '--windowed',
        '--name=Voitext_Setup',
        *ico_arg,
        '--add-data', f'{DIST / APP_EXE};.',
        '--add-data', f'{ROOT / "voitext.ico"};.',
        str(ROOT / 'installer.py'),
    ]

    print(f'  Команда: {" ".join(cmd)}\n')
    subprocess.run(cmd, check=True)

    setup_exe = DIST / 'Voitext_Setup.exe'
    if setup_exe.exists():
        size_mb = setup_exe.stat().st_size / (1024 * 1024)
        print(f'\n  ✓ Создан Установщик: {setup_exe} ({size_mb:.1f} MB)')
    else:
        print('  ✗ Установщик не найден!')
        sys.exit(1)


def main():
    print(f"""
╔══════════════════════════════════════════════╗
║   Voitext Installer Builder v{APP_VERSION}          ║
║   Голосовой ввод текста                      ║
╚══════════════════════════════════════════════╝
""")

    generate_icon()
    build_exe()
    build_custom_setup()

    step('Готово!')
    print(f'  Портативный EXE: {DIST / APP_EXE}')
    setup_exe = DIST / 'Voitext_Setup.exe'
    if setup_exe.exists():
        print(f'  Файл Установки:  {setup_exe}')
    print()


if __name__ == '__main__':
    main()
