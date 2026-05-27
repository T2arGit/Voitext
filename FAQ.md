# Voitext - Examples and FAQ

## Examples

### Example 1: Basic Voice-to-Text

```python
# User interface will handle this, but here's the flow:
# 1. Click "Start Recording"
# 2. Speak: "Привет, как дела?"
# 3. System recognizes and displays: "Привет, как дела?"
# 4. Click "Insert Text"
# 5. Text appears in your document
```

### Example 2: Using Advanced Filtering

```python
from text_processor import NoiseFilter, LanguageHelper

# Raw recognized text
raw = "мм привет эм как дела хм все ли верно"

# Create filter
filter_obj = NoiseFilter()

# Apply filtering
filtered = filter_obj.filter_text(raw, language='ru-RU')
# Result: "привет как дела все ли верно"

# Apply capitalization
final = LanguageHelper.capitalize_sentences(filtered, language='ru-RU')
# Result: "Привет как дела все ли верно"
```

### Example 3: Safe Text Insertion

```python
from screen_manager import StableTextInsertion

# Create insertion manager
inserter = StableTextInsertion()

# Insert text safely
text = "Это важный текст для вставки"
success, message = inserter.insert_text_safely(text)

if success:
    print("✓ Text inserted successfully")
else:
    print(f"✗ {message}")
    # Try alternative method
```

### Example 4: Window Detection

```python
from screen_manager import WindowManager

# Get all open windows
windows = WindowManager.get_all_windows()

print("Open windows:")
for w in windows:
    print(f"  - {w.title} at ({w.x}, {w.y})")

# Find active window
active = WindowManager.get_active_window()
print(f"Active window: {active.title}")

# Get window at specific location
window_at_point = WindowManager.get_window_at_point(100, 100)
if window_at_point:
    print(f"Window at (100, 100): {window_at_point.title}")
```

### Example 5: Custom Language Support

```python
from text_processor import NoiseFilter

# Add custom filler patterns
class CustomNoiseFilter(NoiseFilter):
    FILLER_SOUNDS = {
        **NoiseFilter.FILLER_SOUNDS,
        'pt-BR': [  # Brazilian Portuguese
            (r'\bné\b', 'portuguese_filler'),
            (r'\báh\b', 'portuguese_sound'),
        ]
    }

# Use custom filter
custom_filter = CustomNoiseFilter()
text = custom_filter.filter_text("né como você está áh", language='pt-BR')
```

### Example 6: Batch Processing

```python
from text_processor import SmartTextProcessor

# Process multiple voice inputs
inputs = [
    "мм привет",
    "как дела эм",
    "хм все верно?"
]

processor = SmartTextProcessor('ru-RU')
config = {
    'filter_noise': True,
    'auto_capitalize': True,
}

results = []
for text in inputs:
    processed = processor.process(text, config)
    results.append(processed)
    print(f"{text} → {processed}")
```

### Example 7: Integration with Other Applications

```python
import time
from screen_manager import StableTextInsertion, WindowManager

# Activate target application
WindowManager.activate_window("Microsoft Word")
time.sleep(0.5)

# Insert text
inserter = StableTextInsertion()
success, _ = inserter.insert_text_safely("Hello, World!")

if success:
    # Document saved automatically
    pass
```

---

## FAQ - Frequently Asked Questions

### Installation & Setup

**Q: Python is not recognized after installation**
A: 
1. Restart your computer
2. Or add Python to PATH manually:
   - Settings → System → Advanced system settings
   - Environment variables → Add Python directory
   - Typically: `C:\Users\YourName\AppData\Local\Programs\Python\Python310`

**Q: ModuleNotFoundError when running**
A:
1. Ensure you're in the correct directory
2. Activate virtual environment: `venv\Scripts\activate`
3. Reinstall dependencies: `pip install -r requirements.txt`

**Q: PyAudio installation fails**
A:
1. Try: `pip install pipwin` then `pipwin install pyaudio`
2. Or use pre-built wheel: `pip install --only-binary :all: pyaudio`
3. On Linux: `sudo apt-get install python3-dev portaudio19-dev`

### Microphone & Audio

**Q: Microphone not detected**
A:
1. Check Settings → Sound → Input devices
2. Select correct microphone
3. Test with Windows Sound Recorder
4. Restart Voitext

**Q: Poor recognition accuracy**
A:
1. Speak clearly at normal pace
2. Increase "Noise Adjustment Duration" in Settings
3. Reduce background noise
4. Check microphone quality
5. Try different microphone if available

**Q: Recognition timeout errors**
A:
1. Speak within 30 seconds of starting recording
2. Check internet connection
3. Check Google's API status (used for recognition)
4. Try again in a few moments

**Q: "Request error" when trying to recognize**
A:
1. Check internet connection
2. Verify no firewall blocking Google APIs
3. Try restarting the application
4. Check Google's API status

### Text Recognition & Processing

**Q: Text is recognized but with wrong language**
A:
1. Check language setting in Settings dialog
2. Ensure you're actually speaking that language
3. Save settings
4. Restart application

**Q: Filler sounds are not being removed**
A:
1. Enable "Filter noise" in configuration
2. Verify language setting is correct
3. Try manual editing of text
4. Check ADVANCED_FEATURES.md for details

**Q: Auto-capitalization not working**
A:
1. Enable in Settings → Formatting
2. Check config file: `voitext_config.json`
3. Set `"auto_capitalize": true`
4. Restart if needed

**Q: Spacing after punctuation not working**
A:
1. Enable in Settings
2. Recognized text must have punctuation
3. Check config: `"add_space_after_period": true`

### Text Insertion

**Q: Text not inserting into field**
A:
1. Click on text field first to give it focus
2. Use "Select Target" button
3. Try simple text first (like "hello")
4. Check if application allows keyboard input
5. Some applications (games, secure fields) may block input

**Q: Text inserts in wrong place**
A:
1. Use "Select Target" to pick the correct field
2. Click directly in text field before inserting
3. Close other applications that might steal focus

**Q: Text appears scattered/corrupted**
A:
1. Reduce keyboard input speed (increase delay)
2. Try clipboard method (more reliable)
3. Check keyboard layout matches system
4. Check for keyboard interception software

**Q: Punctuation is wrong**
A:
1. Voice recognition might misinterpret
2. Manually edit recognized text before inserting
3. Check language setting
4. Try speaking punctuation clearly ("period", "comma")

### Application Performance

**Q: Application uses too much memory**
A:
1. Close other applications
2. Restart Voitext
3. Check Task Manager for other processes
4. Memory usage peaks during recognition (normal)

**Q: Recognition is slow**
A:
1. Check internet connection speed
2. Close other applications using network
3. Try shorter phrases
4. Check Google API status

**Q: Application crashes**
A:
1. Update graphics drivers
2. Run Windows Update
3. Try compatibility mode
4. Reinstall PyQt6: `pip install --upgrade PyQt6`

### Settings & Configuration

**Q: How to change default language?**
A:
1. Open Settings in application
2. Select desired language
3. Click Save
4. Or manually edit `voitext_config.json`

**Q: How to enable/disable features?**
A:
Edit `voitext_config.json`:
```json
{
  "auto_capitalize": true,
  "add_space_after_period": true,
  "confirm_insert": true
}
```

**Q: How to reset to default settings?**
A:
1. Delete `voitext_config.json`
2. Restart application
3. New default config will be created

**Q: How to backup settings?**
A:
1. Copy `voitext_config.json` to safe location
2. Restore by copying back when needed
3. Settings roam with your profile on Windows

### Advanced

**Q: How to use Voitext with Python code?**
A:
```python
from text_processor import SmartTextProcessor
from screen_manager import StableTextInsertion

# Your code here
processor = SmartTextProcessor('ru-RU')
```

**Q: Can I add custom filler words?**
A:
Yes! Edit `text_processor.py` and add to `FILLER_SOUNDS` dictionary

**Q: How to integrate with other applications?**
A:
See ADVANCED_FEATURES.md for integration examples

**Q: Is there offline speech recognition?**
A:
Not yet. Current version requires internet for Google Speech API.

**Q: How to disable automatic updates?**
A:
Voitext doesn't have auto-update. Manual updates required.

### Troubleshooting

**Q: Application won't start**
A:
1. Open Command Prompt
2. Navigate to Voitext folder
3. Run: `python main.py`
4. Note any error messages
5. Check Python installation

**Q: Random crashes with no error**
A:
1. Check Event Viewer for system errors
2. Update all drivers
3. Try running as Administrator
4. Disable hardware acceleration if available

**Q: Microphone works in other apps but not Voitext**
A:
1. Give Voitext microphone permission
2. Check Windows Settings → Privacy → Microphone
3. Try restarting Voitext
4. Restart Windows if needed

**Q: Network timeout errors**
A:
1. Check internet connection
2. Try again in a moment
3. Check if Google APIs are blocked
4. Verify no proxy/VPN issues

### Getting Help

**Q: Where to report bugs?**
A:
1. Note the exact error message
2. Include your Windows version
3. Include Python version: `python --version`
4. Describe steps to reproduce
5. Check README.md for similar issues

**Q: How to request features?**
A:
1. Describe the feature clearly
2. Explain why it's useful
3. Provide examples if possible
4. Check if feature already exists

**Q: Where is documentation?**
A:
- README.md - Main documentation
- SETUP_INSTRUCTIONS.md - Installation guide
- ADVANCED_FEATURES.md - Advanced capabilities
- This file (FAQ) - Common questions

---

## Keyboard Shortcuts (if enabled)

Future version shortcuts:
- `Ctrl+Shift+V` - Toggle recording
- `Ctrl+Shift+I` - Insert text
- `Ctrl+Shift+C` - Clear text

(Currently only available through UI buttons)

## Tips & Tricks

### Tip 1: Test With Simple Phrases
Start with "hello" or "привет" to verify setup works

### Tip 2: Use Clipboard Method
Paste method is more reliable than direct typing for long texts

### Tip 3: Practice Speaking Clearly
Voice recognition improves with clear, natural speech

### Tip 4: Adjust Noise Duration
For noisy environments, increase "Noise Adjustment Duration"

### Tip 5: Use With Notes App
Simple apps like Notepad work best for testing

### Tip 6: Monitor Window Permissions
Some applications restrict keyboard input (security features)

### Tip 7: Multiple Languages in Phrase
Try to speak one language consistently
Mixed languages may reduce accuracy

### Tip 8: Regular Breaks
Microphone may need brief breaks for accurate recognition

---

**Still need help?** Refer to the main documentation files or check System Requirements section.

**Version**: 1.0.0  
**Last Updated**: May 2026
