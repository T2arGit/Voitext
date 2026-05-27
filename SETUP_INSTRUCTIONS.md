# Voitext - Setup Instructions (Windows)

## Prerequisites Check

Before installing Voitext, ensure you have:
- Windows 7 or later
- Python 3.8+ installed
- Working microphone
- Internet connection

## Step 1: Install Python

1. Download Python from https://www.python.org/downloads/
2. Run the installer
3. **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now"

Verify installation:
```powershell
python --version
pip --version
```

## Step 2: Set Up Project Directory

1. Open Command Prompt (Win+R, type `cmd`)
2. Navigate to project folder:
```powershell
cd "d:\0\proect\Програмки\Voitext"
```

## Step 3: Create Virtual Environment (Recommended)

This isolates the project dependencies:

```powershell
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your command prompt.

## Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

This will install:
- PyQt6 (GUI framework)
- SpeechRecognition (speech API wrapper)
- PyAudio (microphone access)
- PyInput (keyboard/mouse control)
- Pillow (image processing)
- Requests (HTTP library)

### Troubleshooting Installation

**PyAudio Installation Issues**:

If PyAudio fails, try:
```powershell
pip install pipwin
pipwin install pyaudio
```

Or use pre-built wheel:
```powershell
pip install --only-binary :all: pyaudio
```

## Step 5: Run the Application

```powershell
python main.py
```

The Voitext window should open.

## Step 6: Grant Microphone Permissions

Windows 10/11:
1. Go to Settings → Privacy & security → Microphone
2. Allow apps to access your microphone
3. Enable "Python" or "Command Prompt" (depending on how you run the app)

## First Run Configuration

When you first run the app:
1. Check "Settings" to configure language and preferences
2. Click "Select Target" and pick a text field for testing
3. Click "Start Recording" and speak a phrase
4. Click "Insert Text" to test insertion

## Creating a Desktop Shortcut

### Method 1: Quick Access

1. Right-click on Desktop → New → Shortcut
2. Location: `python.exe d:\0\proect\Програмки\Voitext\main.py`
3. Name: "Voitext"
4. Click Create

### Method 2: Batch File Shortcut

Create `run_voitext.bat` in the project folder:

```batch
@echo off
cd /d "d:\0\proect\Програмки\Voitext"
call venv\Scripts\activate
python main.py
pause
```

Then create shortcut to this batch file.

## Auto-Start on Boot (Optional)

1. Press Win+R, type: `shell:startup`
2. Copy your shortcut to this folder
3. Now Voitext will start automatically

## Common Issues & Solutions

### "Python is not recognized"
- Add Python to PATH:
  - Settings → System → Advanced system settings
  - Environment variables → Add Python path
  - Restart Command Prompt

### Microphone not detected
- Check audio device in Settings → Sound
- Restart the application
- Try different input device if available
- Check Device Manager for audio drivers

### "ModuleNotFoundError" when running
- Ensure you're in the correct directory
- Activate virtual environment: `venv\Scripts\activate`
- Reinstall requirements: `pip install -r requirements.txt`

### Application crashes on startup
- Update GPU drivers (especially for display rendering)
- Try running in compatibility mode (Right-click → Properties)
- Check Windows is fully updated
- Reinstall PyQt6: `pip install --upgrade PyQt6`

### Text not inserting into field
- Ensure the text field is visible and accessible
- Check if the application has focus
- Try using "Select Target" to pick the field again
- Some applications (browsers, games) may block input

### Poor microphone quality
- Move closer to microphone
- Reduce background noise
- Increase "Noise Adjustment Duration" in settings
- Check microphone settings in Windows Sound settings

## Updating the Application

To update to a newer version:

1. Backup your settings:
```powershell
copy voitext_config.json voitext_config.json.backup
```

2. Download new version

3. Reinstall dependencies:
```powershell
pip install -r requirements.txt --upgrade
```

4. Run the application

## Uninstall

To completely remove:

1. Close the application
2. Delete the Voitext folder
3. (Optional) Remove virtual environment:
```powershell
deactivate
Remove-Item -Recurse venv
```

## Advanced Configuration

### Command Line Arguments (if added in future)

```powershell
python main.py --language en-US --no-confirm
```

### Environment Variables

```powershell
set VOITEXT_CONFIG="C:\Custom\Path\config.json"
python main.py
```

### Debug Mode

For troubleshooting:
```powershell
python -u main.py  # Unbuffered output
```

## Performance Tuning

### For Slow Computers
- Close unnecessary applications
- Reduce other audio input
- Increase noise adjustment duration
- Use shorter phrases

### For Fast Computers
- No special configuration needed
- Application is optimized for low resource usage

## Network Requirements

- Minimum: 1 Mbps upload speed for speech API
- Recommended: 5+ Mbps for reliable performance
- Works over WiFi and 4G/5G

## Support Resources

- **Official Docs**: README.md in project folder
- **Configuration**: voitext_config.json
- **Logs**: Check console output for errors

## Next Steps

After successful installation:
1. Read README.md for detailed features
2. Explore Settings for customization
3. Practice with different languages
4. Report any issues found

---

**Setup Status**: Complete ✓

You're ready to use Voitext!

For questions or issues, refer to README.md or check the troubleshooting guide above.
