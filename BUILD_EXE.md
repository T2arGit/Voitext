# Voitext - Building Executable (.exe)

Guide to create a standalone `.exe` file for Windows without requiring Python installation.

## Quick Build (Recommended)

### Step 1: Run Build Script
Double-click `build.bat` in the Voitext folder:
```
Voitext/
└── build.bat  ← Double-click this
```

### Step 2: Wait for Build
The script will:
1. Install PyInstaller (if not present)
2. Build the executable
3. Create `dist/Voitext.exe`

### Step 3: Run Executable
After build completes:
1. Find `dist/Voitext.exe`
2. Double-click to run
3. Done! No Python needed

---

## Manual Build

### Step 1: Install PyInstaller
```powershell
pip install pyinstaller
```

### Step 2: Run Build Command
```powershell
# Option A: Using .bat file
build.bat

# Option B: Using Python script
python build.py

# Option C: Using PyInstaller directly
pyinstaller --onefile --windowed --name Voitext main.py
```

### Step 3: Find Executable
```
Voitext/
└── dist/
    └── Voitext.exe  ← Your executable!
```

---

## Advanced: Using Spec File

For more control, use the provided spec file:

```powershell
pyinstaller voitext.spec
```

This file configures:
- Icon for executable
- Hidden imports for all modules
- Data files (config)
- Windowed mode (no console)
- Output naming and location

---

## Creating Desktop Shortcut

### Method 1: Manual Shortcut
1. Right-click Desktop → New → Shortcut
2. Location: `C:\full\path\to\dist\Voitext.exe`
3. Name: `Voitext`
4. Click Create
5. (Optional) Right-click shortcut → Properties → Change Icon

### Method 2: Batch File Shortcut
Create `CreateShortcut.bat`:
```batch
@echo off
REM Create desktop shortcut
set DESKTOP=%USERPROFILE%\Desktop
set EXE=%CD%\dist\Voitext.exe
set SHORTCUT=%DESKTOP%\Voitext.lnk

powershell -Command "$WshShell = New-Object -ComObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%SHORTCUT%'); $Shortcut.TargetPath = '%EXE%'; $Shortcut.Save()"

echo Shortcut created on Desktop
```

### Method 3: PowerShell Shortcut
```powershell
$DesktopPath = [System.Environment]::GetFolderPath([System.Environment+SpecialFolder]::Desktop)
$ShortcutPath = Join-Path $DesktopPath "Voitext.lnk"
$TargetPath = "$PSScriptRoot\dist\Voitext.exe"

$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $TargetPath
$Shortcut.WorkingDirectory = Split-Path $TargetPath
$Shortcut.Save()

Write-Host "Shortcut created at: $ShortcutPath"
```

---

## Installation (Optional)

### Install to Program Files

```powershell
# Create directory
New-Item -ItemType Directory -Path "C:\Program Files\Voitext" -Force

# Copy executable
Copy-Item "dist\Voitext.exe" "C:\Program Files\Voitext\"

# Create shortcut in Start Menu
# See "Creating Desktop Shortcut" section above
```

### Add to PATH (Optional)
Allows running `voitext` from any command prompt:

1. Copy `dist/Voitext.exe` to `C:\Program Files\Voitext\`
2. Open Settings → System → About → Advanced system settings
3. Environment variables → New (User)
4. Variable name: `Path`
5. Variable value: `C:\Program Files\Voitext`
6. Click OK
7. Restart Command Prompt
8. Test: `voitext` in any terminal

---

## Build Process Details

### What PyInstaller Does

1. **Analyzes** Python code for imports
2. **Bundles** Python runtime
3. **Includes** all dependencies
4. **Compiles** to executable
5. **Creates** single `.exe` file (or folder)

### Output Structure

```
dist/
├── Voitext.exe          # Main executable (80-120 MB)
├── voitext_config.json  # Configuration
└── [Libraries]          # Python runtime & deps
```

### File Sizes

| Component | Size |
|-----------|------|
| Python runtime | ~40 MB |
| Dependencies | ~30 MB |
| Application code | ~5 MB |
| **Total** | **~80 MB** |

### Build Time

- First build: 2-3 minutes (slower, more analysis)
- Subsequent: 1-2 minutes (faster, cached)

---

## Troubleshooting Build Issues

### Error: "PyInstaller not found"
**Solution:**
```powershell
pip install pyinstaller
```

### Error: "main.py not found"
**Solution:**
Ensure you're in the Voitext directory:
```powershell
cd d:\0\proect\Програмки\Voitext
build.bat
```

### Error: "Missing module X"
**Solution:**
Add to hidden imports in `.spec` file:
```python
hiddenimports=['module_name']
```

### Error: "Permission denied"
**Solution:**
Run Command Prompt as Administrator (right-click → Run as Administrator)

### Executable too large
**Solution:**
Use folder distribution instead of onefile:
```powershell
pyinstaller main.py
# Creates dist/Voitext/ instead of Voitext.exe
```

### Executable won't start
**Solution:**
1. Check dependencies installed: `pip install -r requirements.txt`
2. Try windowed mode disabled: `--console`
3. Check Windows Event Viewer for errors

---

## Optimization

### Reduce Executable Size

```powershell
# Use UPX compression (if installed)
pyinstaller --upx-dir=C:\path\to\upx main.py

# Or exclude debug symbols
pyinstaller --strip main.py
```

### Faster Load Time

```powershell
# Compile Python files
pyinstaller --onefile --compile-all main.py
```

---

## Distribution

### Share Executable

**Option 1: Single File**
- Just send `dist/Voitext.exe` (80-120 MB)
- Recipient runs immediately, no installation needed

**Option 2: Installer** (Advanced)
Use tools like NSIS to create Windows installer:
```
- Voitext_Setup.exe (installer)
- Installs to Program Files
- Creates Start Menu shortcut
- Adds uninstall option
```

**Option 3: Portable**
- Create `Voitext_Portable.exe`
- Can run from USB or any location
- No installation required

---

## Advanced Configuration

### Customize Build

Edit `voitext.spec` to:
- Change icon: `icon='your_icon.ico'`
- Change name: `name='CustomName'`
- Add splash screen
- Include additional data files
- Configure console/windowed mode

### Add Version Info

```powershell
# Create version file
pyinstaller \
  --name Voitext \
  --version-file version.txt \
  main.py
```

version.txt format:
```
VSVersionInfo(
    ffi=FixedFileInfo(
        mask=0x3f,
        mask_flags=0x3f,
        up_mask=0x3f,
        up_flags=0x3f,
        down=0x10000,
        down_flags=0x10,
    ),
    ...
)
```

---

## Testing Executable

### Basic Test
```powershell
# Run directly
dist\Voitext.exe

# Should open GUI without any Python windows
```

### Troubleshoot Test
```powershell
# Run with console output (add --console to build)
dist\Voitext.exe 2>&1 | Out-String

# Check for errors
```

### Full Test Checklist
- [ ] Executable runs without Python installed
- [ ] GUI appears correctly
- [ ] Microphone detection works
- [ ] Speech recognition works
- [ ] Text insertion works
- [ ] Settings save/load works
- [ ] All buttons respond
- [ ] No console window appears

---

## Next Steps

### For Users
1. Double-click `build.bat`
2. Wait for build to complete
3. Run `dist/Voitext.exe`
4. Create desktop shortcut (optional)

### For Developers
1. Customize `voitext.spec`
2. Add version information
3. Create installer with NSIS
4. Sign executable (if needed)
5. Distribute

### For Distribution
1. Build executable
2. Create installer (optional)
3. Test thoroughly
4. Create documentation
5. Package and distribute

---

## Troubleshooting Checklist

If executable won't run:
1. [ ] Check dependencies: `pip install -r requirements.txt`
2. [ ] Try rebuilding: `build.bat`
3. [ ] Check Python version: `python --version` (need 3.8+)
4. [ ] Try console mode for debugging: `pyinstaller --console main.py`
5. [ ] Check Windows Event Viewer for errors
6. [ ] Ensure all modules import correctly: `python -c "import main"`
7. [ ] Run as Administrator (right-click → Run as administrator)
8. [ ] Check firewall/antivirus not blocking

---

## References

- **PyInstaller Docs:** https://pyinstaller.readthedocs.io/
- **PyInstaller GitHub:** https://github.com/pyinstaller/pyinstaller
- **Common Issues:** https://pyinstaller.readthedocs.io/en/stable/common-issues-and-gotchas.html

---

**Version:** 1.0.0  
**Status:** Ready for Distribution  
**Last Updated:** May 2026

For help with building, see troubleshooting section above or refer to PyInstaller documentation.
