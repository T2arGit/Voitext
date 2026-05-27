# Voitext - Quick Start Guide

Get up and running with Voitext in just a few minutes!

## 30-Second Setup (Windows)

1. **Download Python** (if not installed)
   - Go to https://www.python.org/downloads/
   - Choose Windows installer
   - Run and check "Add Python to PATH"

2. **Double-click `run.bat`**
   - Located in the Voitext folder
   - This installs everything and starts the app

3. **Done!** 🎉
   - Application opens automatically

## First Run Checklist

- [ ] Microphone is connected and enabled
- [ ] Windows microphone permissions are granted
- [ ] Internet connection is active
- [ ] No other voice apps are using microphone

## Basic Usage (5 minutes)

### Step 1: Start Recording
1. Click the blue **"🎙 Start Recording"** button
2. Status changes to "Listening..."
3. Speak into your microphone

### Step 2: Speak Naturally
- Speak at normal pace
- Don't whisper
- Clear pronunciation helps
- Can speak for up to 30 seconds

### Step 3: Review Text
- Recognized text appears in the text box
- Edit if needed
- Text is automatically capitalized

### Step 4: Insert Text
1. Click on the text field where you want text
2. Click **"✓ Insert Text"** button
3. Text appears in your field

### Done! 
Repeat for more text or close the application.

## Common Setups

### Setup for Email Writing
```
1. Open email application
2. Click in email body field
3. Click "Select Target" in Voitext
4. Follow prompts to select field
5. Start recording
6. Insert text
```

### Setup for Document Writing
```
1. Open Word/Google Docs
2. Click in document
3. Start Voitext
4. Record voice
5. Click Insert
6. Continue typing
```

### Setup for Chat/Messaging
```
1. Open chat application
2. Click in message field
3. Start Voitext
4. Record message
5. Insert when ready
6. Send message
```

## Keyboard Layout Issue

**If text looks wrong:**

1. Go to Settings (⚙ button)
2. Check language matches your voice
3. If English but typing Russian: Change to English
4. Save and try again

## No Text Appearing?

**Checklist:**
1. ✓ Microphone is plugged in
2. ✓ Volume is turned up
3. ✓ Internet is working (shows in status bar)
4. ✓ You spoke for at least 1-2 seconds
5. ✓ No other app is using microphone

**If still no text:**
1. Click "Settings"
2. Increase "Noise Adjustment Duration" to 3-5 seconds
3. Speak in quieter room
4. Try again

## Text Won't Insert?

**Try these steps:**
1. Click the text field you want to edit
2. Wait 1 second
3. In Voitext, click "Insert Text"
4. If still no luck:
   - Try Notepad first (always works)
   - Check if application blocks keyboard input
   - Use "Select Target" button

## Settings Explained

### Language
- Choose language you'll be speaking
- English, Russian, German, French, Spanish, Ukrainian available

### Noise Adjustment
- How long to listen for background noise
- Higher = better in noisy places
- Lower = faster response

### Auto-capitalize
- ✓ = Sentences start with capital letter
- ✗ = keep original capitalization

### Add Space After Period
- ✓ = "Hello.World" becomes "Hello. World"
- ✗ = Keep original spacing

### Confirm Before Insert
- ✓ = Ask before inserting text
- ✗ = Insert immediately

## Tips for Best Results

### 🎤 Microphone
- Use quality microphone
- Position 6-8 inches from mouth
- Avoid background noise
- Windows can cause sound issues

### 🗣️ Speaking
- Speak naturally and clearly
- Don't rush words
- Normal conversation pace
- Avoid whispering

### 🌐 Network
- Stable internet required
- Upload speed should be 1+ Mbps
- WiFi works, but wired is better
- No VPN usually works better

### 📝 Text Fields
- Click field before inserting
- Some apps block keyboard input
- Web forms usually work
- Password fields won't work (by design)

## Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| No microphone found | Check Device Manager, reinstall drivers |
| Poor recognition | Increase noise adjustment, speak clearly |
| Text won't insert | Click field first, try Notepad |
| Wrong language | Check language in Settings |
| Slow processing | Check internet, close other apps |
| App crashes | Restart, update graphics drivers |

## Example Phrases to Try

**Russian:**
- "Привет, как дела?"
- "Скажи мне что-нибудь интересное"
- "Я люблю использовать голос"

**English:**
- "Hello, how are you?"
- "Tell me something interesting"
- "I love using voice input"

**German:**
- "Hallo, wie geht es dir?"
- "Das ist eine tolle Funktion"
- "Ich bin beeindruckt"

## File Locations

**Config file (settings):**
```
Voitext folder → voitext_config.json
```

**Application file:**
```
Voitext folder → main.py
```

**Logs (if troubleshooting):**
```
See console output when running
```

## Advanced Options

### Custom Settings
Edit `voitext_config.json` directly:
```json
{
  "language": "en-US",
  "noise_duration": 2,
  "auto_capitalize": true
}
```

### Python Integration
For developers:
```python
from text_processor import SmartTextProcessor

processor = SmartTextProcessor('en-US')
text = processor.process("your text", {
    'filter_noise': True,
    'auto_capitalize': True
})
```

## Getting More Help

1. **Basic questions** → Read FAQ.md
2. **Technical details** → See ADVANCED_FEATURES.md
3. **Installation issues** → Check SETUP_INSTRUCTIONS.md
4. **General info** → Read README.md

## Next Steps

1. ✅ Complete 30-second setup above
2. ✅ Try with Notepad first
3. ✅ Adjust settings as needed
4. ✅ Use with your preferred apps
5. ✅ Report any issues

## Support

**Application won't start?**
- Open Command Prompt in Voitext folder
- Type: `python main.py`
- Note any error messages
- Check SETUP_INSTRUCTIONS.md

**Still having issues?**
- Restart your computer
- Reinstall dependencies: `pip install -r requirements.txt`
- Check Windows is up to date
- Try in a different application

---

## Keyboard Shortcuts (Coming Soon)

Future versions will include:
- `Ctrl+Shift+V` - Start/stop recording
- `Ctrl+Shift+I` - Insert text
- `Ctrl+Shift+C` - Clear text

Currently only available via UI buttons.

---

## Before Reporting Issues

1. **Restart** the application
2. **Update** Windows and drivers
3. **Check** internet connection
4. **Test** with Notepad first
5. **Read** FAQ.md for your issue
6. **Try** steps in SETUP_INSTRUCTIONS.md

---

**Enjoy Voitext!** 🎉

For questions or feedback, check the documentation files included in your package.

**Version**: 1.0.0
**Last Updated**: May 2026
