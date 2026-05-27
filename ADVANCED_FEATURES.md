# Voitext - Advanced Features Guide

## Overview

This document describes the advanced features and capabilities of Voitext, including the smart noise filtering system, language support, and screen access management.

## 1. Smart Noise Filtering System

### How It Works

The noise filtering system uses language-specific patterns to identify and remove filler sounds while preserving meaningful speech.

#### Language Support

Voitext supports intelligent filtering for multiple languages:

- **Russian (ru-RU)**: Detects эм, хм, м, мм, ухе, and prolonged vowels
- **English (en-US)**: Detects um, uh, hmm, ah, like, you know, yeah
- **German (de-DE)**: Detects äh, ähem, hm, mm
- **French (fr-FR)**: Detects euh, euuh, hmm, ahh
- **Spanish, English (UK), Ukrainian**: Basic multi-language support

### Filtering Modes

**Standard Mode** (default):
- Removes common filler words
- Preserves meaningful speech
- Fixes spacing
- Removes duplicate punctuation

**Aggressive Mode**:
- More aggressive filtering
- Can be enabled for noisy environments
- May remove some edge case fillers
- Risk: Could remove parts of actual words (disabled by default)

### Configuration

Edit `voitext_config.json` to adjust filtering:

```json
{
  "language": "ru-RU",
  "filter_noise": true,
  "auto_capitalize": true,
  "add_space_after_period": true
}
```

### Filtering Statistics

The system tracks filtering metrics:
- Total characters filtered
- Filler sounds removed
- Pauses removed
- Spacing corrections applied

Access via API:
```python
from text_processor import NoiseFilter

filter = NoiseFilter()
text = filter.filter_text("мм привет эм мир", language='ru-RU')
stats = filter.get_statistics()
print(stats)
# Output: {'total_filtered': X, 'filler_sounds_removed': Y, ...}
```

## 2. Language-Specific Features

### Smart Capitalization

Capitalization adapts to language rules:

```python
from text_processor import LanguageHelper

text = "hello. world. python."
result = LanguageHelper.capitalize_sentences(text, language='en-US')
# Output: "Hello. World. Python."
```

### Punctuation and Spacing

Automatic fixing of:
- Missing spaces after punctuation
- Spacing before punctuation
- Language-specific quote marks

For Russian:
```
Input: 'привет,мир'
Output: 'привет, мир'
```

### Quote Handling

Language-specific quote conversion:
- Russian: converts to « и »
- English: keeps "  "
- Others: default handling

```python
text = LanguageHelper.fix_quotes('"Hello"', language='ru-RU')
# Output: '«Hello»'
```

## 3. Stable Screen Access

### Safety Features

Voitext includes multiple safeguards for stable screen access:

#### Failure Prevention
- Consecutive failure tracking
- Automatic cooldown periods
- Safe access timeout management
- Multiple insertion method fallbacks

#### Methods (in order of reliability)
1. **Clipboard Method**: Most reliable
   - Copies text to clipboard
   - Sends Ctrl+V
   - Restores original clipboard

2. **Keyboard Method**: Reliable for most apps
   - Types character by character
   - Configurable delay
   - Works with most text fields

3. **Fast Keyboard Method**: Quick input
   - Minimal delays between keys
   - For fast-processing applications
   - Less reliable for some inputs

### Window Detection

Detect and manage windows:

```python
from screen_manager import WindowManager

# Get all visible windows
windows = WindowManager.get_all_windows()
for window in windows:
    print(f"{window.title}: ({window.x}, {window.y})")

# Get window at specific point
window = WindowManager.get_window_at_point(100, 100)

# Get active window
active = WindowManager.get_active_window()

# Activate window by title
WindowManager.activate_window("Notepad")
```

### Safe Text Insertion

Use the high-level API for safest insertion:

```python
from screen_manager import StableTextInsertion

inserter = StableTextInsertion()
success, message = inserter.insert_text_safely(
    "Your text here",
    wait_for_focus=True
)

if success:
    print("Text inserted successfully")
else:
    print(f"Failed: {message}")
```

### Failure Recovery

The system automatically:
1. Detects insertion failures
2. Resets failure counter on success
3. Enforces safety intervals
4. Tries multiple methods

Configuration:
```python
from screen_manager import ScreenSafetyManager

safety = ScreenSafetyManager()
safety.min_access_interval = 0.1  # Min time between accesses
safety.max_consecutive_failures = 5  # Max failures before cooldown
```

## 4. Advanced Text Processing Pipeline

### Complete Processing Chain

```python
from text_processor import SmartTextProcessor

processor = SmartTextProcessor(language='ru-RU')

text = processor.process(
    raw_text="мм привет эм миру",
    config={
        'filter_noise': True,
        'auto_capitalize': True,
        'add_space_after_period': True,
        'fix_quotes': False,
    }
)
# Output: "Привет миру"
```

### Pipeline Steps

1. **Noise Filtering**: Remove fillers
2. **Capitalization**: Fix sentence starts
3. **Spacing**: Add proper spacing
4. **Quote Fixing**: Convert quote marks
5. **Trimming**: Remove extra whitespace

## 5. Keyboard and Mouse Control

### Direct Keyboard Input

```python
from screen_manager import TextInputManager

input_mgr = TextInputManager()

# Type with normal delay (0.05s between chars)
input_mgr.type_text("Hello World")

# Type quickly (0.01s delay)
input_mgr.type_text_fast("Quick text")

# Paste from clipboard (more reliable)
input_mgr.paste_text("Text from clipboard")
```

### Mouse Control

Get cursor position and interact with UI:

```python
from pynput.mouse import Controller, Listener

mouse = Controller()
# Get current position
x, y = mouse.position

# Move mouse
mouse.position = (100, 100)

# Click detection
def on_click(x, y, button, pressed):
    print(f'Clicked at {x}, {y}')
    return False  # Stop listener

with Listener(on_click=on_click) as listener:
    listener.join()
```

## 6. Performance Tuning

### Optimization Tips

**For slow systems:**
```json
{
  "noise_duration": 2,
  "add_space_after_period": true,
  "auto_capitalize": false
}
```

**For fast systems:**
- Enable all features
- Reduce keyboard delays
- Use aggressive filtering

### Memory Usage

- Base application: ~150MB
- During recognition: ~180-200MB
- Minimal CPU impact

### CPU Optimization

The application uses threading to prevent UI freezing:
- Recognition runs on separate thread
- UI remains responsive
- Can disable features to reduce load

## 7. API Reference

### Core Modules

#### text_processor.py
- `NoiseFilter`: Language-specific noise filtering
- `LanguageHelper`: Language utilities and formatting
- `SmartTextProcessor`: Complete text processing pipeline

#### screen_manager.py
- `WindowManager`: Window detection and management
- `TextInputManager`: Reliable text input methods
- `StableTextInsertion`: High-level stable insertion API
- `AccessibilityHelper`: Accessibility support
- `ScreenSafetyManager`: Safety and failure recovery

### Configuration Options

See `voitext_config.json` for all available settings:

```json
{
  "language": "ru-RU",
  "noise_duration": 1,
  "auto_capitalize": true,
  "add_space_after_period": true,
  "confirm_insert": false,
  "theme": "dark",
  "filter_noise": true,
  "fix_quotes": false
}
```

## 8. Troubleshooting Advanced Features

### Noise Filtering Not Working

1. Check language setting matches your speech
2. Enable in configuration
3. Verify text was recognized first

### Text Insertion Fails

1. Use "Select Target" for specific window
2. Try clicking text field directly
3. Check application security restrictions
4. Enable "Confirm before insert" to verify

### High CPU Usage

1. Close other applications
2. Reduce noise adjustment duration
3. Disable aggressive filtering
4. Check for background processes

### Recognition Accuracy Issues

1. Increase noise adjustment duration
2. Speak more clearly
3. Check microphone quality
4. Try different language setting
5. Reduce background noise

## 9. Extension Points

### Adding Custom Filters

```python
from text_processor import NoiseFilter

class CustomFilter(NoiseFilter):
    FILLER_SOUNDS = {
        **NoiseFilter.FILLER_SOUNDS,
        'custom-lang': [
            (r'\bcustom_filler\b', 'custom_type'),
        ]
    }
```

### Custom Text Processing

```python
from text_processor import SmartTextProcessor

class CustomProcessor(SmartTextProcessor):
    def process(self, text, config):
        # Your custom processing
        return super().process(text, config)
```

### Custom Window Management

```python
from screen_manager import WindowManager

class CustomWindowManager(WindowManager):
    @staticmethod
    def get_custom_windows():
        # Your custom window detection
        pass
```

## 10. Examples

### Complete Voice-to-Text Pipeline

```python
from main import VoitextApp
from text_processor import SmartTextProcessor
from screen_manager import StableTextInsertion

# User records speech
recognized_text = "мм привет эм миру"

# Process the text
processor = SmartTextProcessor('ru-RU')
processed = processor.process(recognized_text, {
    'filter_noise': True,
    'auto_capitalize': True,
})

# Insert into target
inserter = StableTextInsertion()
success, msg = inserter.insert_text_safely(processed)
```

### Batch Voice Input

```python
from text_processor import NoiseFilter

filter_obj = NoiseFilter()
texts = [
    "мм привет",
    "как дела",
    "хм все ли верно"
]

for text in texts:
    filtered = filter_obj.filter_text(text, 'ru-RU')
    print(filtered)
```

---

**For more information**, see README.md and SETUP_INSTRUCTIONS.md
