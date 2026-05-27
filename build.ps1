# Voitext - PowerShell Build Script
# Run with: powershell -ExecutionPolicy Bypass -File build.ps1

Write-Host ""
Write-Host "========================================"
Write-Host "Voitext - Building Executable"
Write-Host "========================================"
Write-Host ""

$script_dir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $script_dir

# Step 1: Check Python
Write-Host "[1/5] Checking Python..." -NoNewline
$python = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host " ✓"
    Write-Host "  $python"
} else {
    Write-Host " ✗"
    Write-Host "ERROR: Python not found"
    Write-Host "Install from: https://www.python.org"
    Read-Host "Press Enter to exit"
    exit 1
}

# Step 2: Virtual environment
Write-Host "[2/5] Virtual environment..." -NoNewline
if (-not (Test-Path "venv")) {
    Write-Host ""
    Write-Host "  Creating venv..."
    python -m venv venv
}
Write-Host " ✓"

# Activate venv
$activate = ".\venv\Scripts\Activate.ps1"
if (Test-Path $activate) {
    & $activate
}

# Step 3: Install dependencies
Write-Host "[3/5] Installing dependencies..." -NoNewline
pip install -q -r requirements.txt 2>$null
Write-Host " ✓"

# Step 4: PyInstaller
Write-Host "[4/5] Installing PyInstaller..." -NoNewline
pip install -q --upgrade pyinstaller 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "  Retrying..."
    pip install --upgrade pyinstaller
}
Write-Host " ✓"

# Step 5: Build
Write-Host "[5/5] Building executable..." -NoNewline
Write-Host ""
Write-Host ""

python -m PyInstaller `
    --name "Voitext" `
    --onefile `
    --windowed `
    --add-data "voitext_config.json:." `
    --hidden-import=PyQt6 `
    --hidden-import=PyQt6.QtCore `
    --hidden-import=PyQt6.QtGui `
    --hidden-import=PyQt6.QtWidgets `
    --hidden-import=PyQt6.sip `
    --hidden-import=speech_recognition `
    --hidden-import=pynput `
    --hidden-import=pynput.keyboard `
    --hidden-import=pynput.mouse `
    --hidden-import=pyaudio `
    --hidden-import=re `
    --hidden-import=json `
    --hidden-import=threading `
    --distpath dist `
    --workpath build `
    --collect-all=PyQt6 `
    main.py

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "========================================"
    Write-Host "✓ Build Complete!"
    Write-Host "========================================"
    Write-Host ""
    
    $exe = Get-Item "dist\Voitext.exe" -ErrorAction SilentlyContinue
    if ($exe) {
        Write-Host "Executable: $($exe.FullName)"
        Write-Host "Size: $([math]::Round($exe.Length / 1MB, 1)) MB"
        Write-Host ""
        Write-Host "Next steps:"
        Write-Host "1. Run: .\dist\Voitext.exe"
        Write-Host "2. Create shortcut on Desktop"
        Write-Host "3. Share with others"
    }
} else {
    Write-Host ""
    Write-Host "ERROR: Build failed"
    Write-Host ""
    Write-Host "Solutions:"
    Write-Host "1. Upgrade PyInstaller: pip install --upgrade pyinstaller"
    Write-Host "2. Install dependencies: pip install -r requirements.txt"
    Write-Host "3. Check Python: python --version"
    Write-Host "4. Run as Administrator"
}

Read-Host "Press Enter to exit"
