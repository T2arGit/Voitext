"""
Voitext — Компактная утилита голосового ввода текста
Нажми Ctrl+Shift+V, скажи текст — он вставится в любое текстовое поле.
"""

import sys
import json
import os
import time
import re
import threading
from pathlib import Path

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QComboBox, QSystemTrayIcon, QMenu,
    QDialog, QFormLayout, QCheckBox, QSlider, QGraphicsDropShadowEffect,
)
from PyQt6.QtCore import (
    Qt, pyqtSignal, QThread, QTimer, QPropertyAnimation,
    QEasingCurve, QSize, QObject,
)
from PyQt6.QtGui import (
    QIcon, QColor, QFont, QPalette, QAction, QPainter, QPixmap,
    QLinearGradient, QRadialGradient, QBrush, QPen,
)

import speech_recognition as sr
import keyboard
import pyperclip

# Import our text processing module
try:
    from text_processor import SmartTextProcessor, NoiseFilter
except ImportError:
    SmartTextProcessor = None
    NoiseFilter = None


# ─── Constants ────────────────────────────────────────────────────────────────

HOTKEY = 'ctrl+shift+v'

# Use persistent Local AppData directory for config and runtime icons
import os
_APPDATA_DIR = Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData" / "Local"))) / "Voitext"
_APPDATA_DIR.mkdir(parents=True, exist_ok=True)

CONFIG_FILE = _APPDATA_DIR / 'voitext_config.json'
CHECKMARK_PATH = _APPDATA_DIR / '.checkmark.png'


def _ensure_checkmark_icon():
    """Generate a small white checkmark PNG for checkbox styling."""
    if CHECKMARK_PATH.exists():
        return
    px = QPixmap(14, 14)
    px.fill(QColor(0, 0, 0, 0))
    p = QPainter(px)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    pen = QPen(QColor(255, 255, 255), 2.2)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    p.setPen(pen)
    from PyQt6.QtCore import QPointF
    p.drawLine(QPointF(2.5, 7), QPointF(5.5, 10.5))
    p.drawLine(QPointF(5.5, 10.5), QPointF(11.5, 3.5))
    p.end()
    px.save(str(CHECKMARK_PATH), 'PNG')

LANGUAGES = {
    'Русский':      'ru-RU',
    'English (US)': 'en-US',
    'English (UK)': 'en-GB',
    'Deutsch':      'de-DE',
    'Français':     'fr-FR',
    'Español':      'es-ES',
    'Українська':   'uk-UA',
}

# ─── Stylesheet ───────────────────────────────────────────────────────────────

STYLESHEET = """
QMainWindow {
    background: transparent;
}

#centralWidget {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 rgba(22, 22, 30, 245),
        stop:1 rgba(32, 28, 42, 245));
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.08);
}

QLabel#titleLabel {
    color: rgba(255, 255, 255, 0.92);
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1px;
}

QLabel#statusLabel {
    color: rgba(255, 255, 255, 0.55);
    font-size: 11px;
    font-weight: 400;
}

QLabel#hotkeyHint {
    color: rgba(255, 255, 255, 0.30);
    font-size: 10px;
}

QPushButton#micButton {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #6C63FF, stop:1 #4834DF);
    color: white;
    border: none;
    border-radius: 24px;
    font-size: 20px;
    font-weight: bold;
    min-width: 48px;
    max-width: 48px;
    min-height: 48px;
    max-height: 48px;
}
QPushButton#micButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #7B73FF, stop:1 #5A45F0);
}
QPushButton#micButton[recording="true"] {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF6B6B, stop:1 #EE4444);
}

QPushButton#settingsButton {
    background: rgba(255, 255, 255, 0.06);
    color: rgba(255, 255, 255, 0.50);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    font-size: 14px;
    min-width: 28px;
    max-width: 28px;
    min-height: 28px;
    max-height: 28px;
    padding: 0;
}
QPushButton#settingsButton:hover {
    background: rgba(255, 255, 255, 0.12);
    color: rgba(255, 255, 255, 0.80);
}

QPushButton#winMinBtn, QPushButton#winCloseBtn {
    background: transparent;
    color: rgba(255, 255, 255, 0.40);
    border: none;
    font-size: 13px;
    font-weight: bold;
    min-width: 24px;
    max-width: 24px;
    min-height: 24px;
    max-height: 24px;
    padding: 0;
}
QPushButton#winMinBtn:hover {
    background: rgba(255, 255, 255, 0.08);
    color: rgba(255, 255, 255, 0.80);
    border-radius: 12px;
}
QPushButton#winCloseBtn:hover {
    background: #E81123;
    color: white;
    border-radius: 12px;
}

QComboBox#langCombo {
    background: rgba(255, 255, 255, 0.06);
    color: rgba(255, 255, 255, 0.75);
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: 8px;
    padding: 4px 8px;
    font-size: 11px;
    min-width: 90px;
}
QComboBox#langCombo::drop-down {
    border: none;
    width: 20px;
}
QComboBox#langCombo::down-arrow {
    image: none;
    border: none;
}
QComboBox#langCombo QAbstractItemView {
    background: rgb(30, 28, 38);
    color: rgba(255, 255, 255, 0.80);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 8px;
    selection-background-color: rgba(108, 99, 255, 0.40);
    padding: 4px;
}
"""

SETTINGS_STYLESHEET = """
QDialog {
    background: rgb(24, 22, 32);
    color: rgba(255, 255, 255, 0.90);
}
QLabel {
    color: rgba(255, 255, 255, 0.80);
    font-size: 12px;
}
QCheckBox {
    color: rgba(255, 255, 255, 0.75);
    font-size: 12px;
    spacing: 8px;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid rgba(255, 255, 255, 0.25);
    background: rgba(255, 255, 255, 0.06);
}
QCheckBox::indicator:checked {
    background: #6C63FF;
    border-color: #6C63FF;
    image: url("CHECKMARK_PLACEHOLDER");
}
QSlider::groove:horizontal {
    background: rgba(255, 255, 255, 0.10);
    height: 4px;
    border-radius: 2px;
}
QSlider::handle:horizontal {
    background: #6C63FF;
    width: 14px;
    height: 14px;
    margin: -5px 0;
    border-radius: 7px;
}
QSlider::sub-page:horizontal {
    background: #6C63FF;
    border-radius: 2px;
}
QPushButton {
    background: #6C63FF;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 8px 20px;
    font-size: 12px;
    font-weight: 600;
}
QPushButton:hover {
    background: #7B73FF;
}
QPushButton#cancelBtn {
    background: rgba(255, 255, 255, 0.08);
    color: rgba(255, 255, 255, 0.60);
}
QPushButton#cancelBtn:hover {
    background: rgba(255, 255, 255, 0.14);
}
QLineEdit#hotkeyInput {
    background: rgba(255, 255, 255, 0.06);
    color: #B8B5FF;
    border: 1px solid rgba(108, 99, 255, 0.40);
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 13px;
    font-weight: 600;
    font-family: 'Consolas', 'Courier New', monospace;
}
QLineEdit#hotkeyInput:focus {
    border-color: #6C63FF;
    background: rgba(108, 99, 255, 0.12);
}
"""


# ─── Voice Recognition Thread ────────────────────────────────────────────────

class VoiceRecognitionThread(QThread):
    """Background thread for voice recognition."""

    text_recognized = pyqtSignal(str)
    error_occurred = pyqtSignal(str)
    status_changed = pyqtSignal(str)
    finished_recording = pyqtSignal()

    def __init__(self, language: str, noise_duration: float = 1.0):
        super().__init__()
        self.language = language
        self.noise_duration = noise_duration
        self._stop = False

    def run(self):
        recognizer = sr.Recognizer()

        try:
            with sr.Microphone() as source:
                self.status_changed.emit('listening')
                recognizer.adjust_for_ambient_noise(source, duration=self.noise_duration)

                while not self._stop:
                    try:
                        audio = recognizer.listen(source, timeout=1.5, phrase_time_limit=30)
                    except sr.WaitTimeoutError:
                        continue

                    self.status_changed.emit('processing')

                    try:
                        text = recognizer.recognize_google(audio, language=self.language)
                        text = self._filter(text)
                        if text.strip():
                            self.text_recognized.emit(text)
                    except sr.UnknownValueError:
                        self.status_changed.emit('listening')
                    except sr.RequestError as e:
                        self.error_occurred.emit(f'API error: {e}')
                        break

        except OSError as e:
            self.error_occurred.emit(f'Микрофон не найден: {e}')
        except Exception as e:
            self.error_occurred.emit(str(e))
        finally:
            self.finished_recording.emit()

    def _filter(self, text: str) -> str:
        """Apply noise filtering."""
        if NoiseFilter:
            nf = NoiseFilter()
            return nf.filter_text(text, self.language, aggressive=False)

        # Basic fallback filter
        fillers = [
            r'\bэ\b', r'\bэм\b', r'\bмм\b', r'\bм\b',
            r'\bхм\b', r'\bа\b', r'\s{2,}',
        ]
        for f in fillers:
            text = re.sub(f, '', text, flags=re.IGNORECASE)
        return re.sub(r'\s+', ' ', text).strip()

    def stop(self):
        self._stop = True


# ─── Hotkey Bridge ────────────────────────────────────────────────────────────

class HotkeyBridge(QObject):
    """
    Bridges the `keyboard` library hotkey callback (runs in a random thread)
    to a Qt signal so the UI can handle it safely.
    """
    triggered = pyqtSignal()

    def __init__(self, hotkey: str):
        super().__init__()
        self._hotkey = hotkey
        self._hook_id = None

    def start(self):
        self._hook_id = keyboard.add_hotkey(self._hotkey, self._on_hotkey, suppress=False)

    def stop(self):
        if self._hook_id is not None:
            keyboard.remove_hotkey(self._hook_id)
            self._hook_id = None

    def _on_hotkey(self):
        self.triggered.emit()


# ─── Hotkey Capture Widget ────────────────────────────────────────────────────

class HotkeyCaptureEdit(QWidget):
    """
    Custom widget that captures a keyboard shortcut when focused.
    Displays the current hotkey and lets the user press a new combination.
    """
    hotkey_changed = pyqtSignal(str)

    # Map Qt modifier flags to readable names
    _MOD_MAP = [
        (Qt.KeyboardModifier.ControlModifier, 'ctrl'),
        (Qt.KeyboardModifier.ShiftModifier,   'shift'),
        (Qt.KeyboardModifier.AltModifier,     'alt'),
    ]

    # Keys to ignore when pressed alone (only modifiers)
    _MODIFIER_KEYS = {
        Qt.Key.Key_Control, Qt.Key.Key_Shift, Qt.Key.Key_Alt,
        Qt.Key.Key_Meta, Qt.Key.Key_AltGr,
    }

    # Friendly key names
    _KEY_NAMES = {
        Qt.Key.Key_Space: 'space', Qt.Key.Key_Return: 'enter',
        Qt.Key.Key_Enter: 'enter', Qt.Key.Key_Tab: 'tab',
        Qt.Key.Key_Escape: 'esc', Qt.Key.Key_Backspace: 'backspace',
        Qt.Key.Key_Delete: 'delete', Qt.Key.Key_Insert: 'insert',
        Qt.Key.Key_Home: 'home', Qt.Key.Key_End: 'end',
        Qt.Key.Key_PageUp: 'page up', Qt.Key.Key_PageDown: 'page down',
        Qt.Key.Key_Up: 'up', Qt.Key.Key_Down: 'down',
        Qt.Key.Key_Left: 'left', Qt.Key.Key_Right: 'right',
        Qt.Key.Key_CapsLock: 'caps lock',
    }
    for _i in range(1, 13):
        _KEY_NAMES[getattr(Qt.Key, f'Key_F{_i}')] = f'f{_i}'

    def __init__(self, current_hotkey: str = '', parent=None):
        super().__init__(parent)
        self._hotkey = current_hotkey
        self._capturing = False

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        from PyQt6.QtWidgets import QLineEdit
        self._edit = QLineEdit()
        self._edit.setObjectName('hotkeyInput')
        self._edit.setReadOnly(True)
        self._edit.setText(self._hotkey.upper())
        self._edit.setPlaceholderText('Нажмите сочетание...')
        self._edit.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._edit.setCursor(Qt.CursorShape.PointingHandCursor)
        self._edit.installEventFilter(self)
        layout.addWidget(self._edit)

    def get_hotkey(self) -> str:
        return self._hotkey

    def eventFilter(self, obj, event):
        from PyQt6.QtCore import QEvent
        if obj is self._edit:
            if event.type() == QEvent.Type.MouseButtonPress:
                self._start_capture()
                return True
            if event.type() == QEvent.Type.KeyPress and self._capturing:
                self._handle_key(event)
                return True
            if event.type() == QEvent.Type.FocusOut and self._capturing:
                self._stop_capture()
                return True
        return super().eventFilter(obj, event)

    def _start_capture(self):
        self._capturing = True
        self._edit.setText('...')
        self._edit.setStyleSheet(
            'border-color: #6C63FF; background: rgba(108,99,255,0.15);'
        )
        self._edit.setFocus()

    def _stop_capture(self):
        self._capturing = False
        self._edit.setText(self._hotkey.upper() if self._hotkey else '')
        self._edit.setStyleSheet('')

    def _handle_key(self, event):
        key = event.key()
        mods = event.modifiers()

        # Escape cancels capture
        if key == Qt.Key.Key_Escape:
            self._stop_capture()
            return

        # Ignore bare modifier presses — wait for a real key
        if Qt.Key(key) in self._MODIFIER_KEYS:
            return

        # Build hotkey string
        parts = []
        for mod_flag, mod_name in self._MOD_MAP:
            if mods & mod_flag:
                parts.append(mod_name)

        # Get key name
        if Qt.Key(key) in self._KEY_NAMES:
            key_name = self._KEY_NAMES[Qt.Key(key)]
        elif Qt.Key.Key_A <= key <= Qt.Key.Key_Z:
            key_name = chr(key).lower()
        else:
            key_name = event.text().lower() if event.text() else ''

        if not key_name:
            return

        parts.append(key_name)
        hotkey_str = '+'.join(parts)

        self._hotkey = hotkey_str
        self._capturing = False
        self._edit.setText(hotkey_str.upper())
        self._edit.setStyleSheet('')
        self.hotkey_changed.emit(hotkey_str)


# ─── Settings Dialog ─────────────────────────────────────────────────────────

class SettingsDialog(QDialog):
    def __init__(self, config: dict, parent=None):
        super().__init__(parent)
        self.config = config.copy()
        self.setWindowTitle('Voitext — Настройки')
        self.setFixedSize(370, 420)
        checkmark_path_css = str(CHECKMARK_PATH).replace('\\', '/')
        self.setStyleSheet(
            SETTINGS_STYLESHEET.replace('CHECKMARK_PLACEHOLDER', checkmark_path_css)
        )
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel('⚙  Настройки')
        title.setFont(QFont('Segoe UI', 14, QFont.Weight.Bold))
        layout.addWidget(title)

        form = QFormLayout()
        form.setSpacing(10)

        # Hotkey capture
        hotkey_label = QLabel('Хоткей записи:')
        self.hotkey_capture = HotkeyCaptureEdit(
            self.config.get('hotkey', HOTKEY)
        )
        form.addRow(hotkey_label, self.hotkey_capture)

        # Auto-capitalize
        self.cb_capitalize = QCheckBox('Заглавные буквы в начале предложений')
        self.cb_capitalize.setChecked(self.config.get('auto_capitalize', True))
        form.addRow(self.cb_capitalize)

        # Spacing after period
        self.cb_space = QCheckBox('Пробел после точки')
        self.cb_space.setChecked(self.config.get('add_space_after_period', True))
        form.addRow(self.cb_space)

        # Show notifications
        self.cb_notifications = QCheckBox('Показывать уведомления в Windows')
        self.cb_notifications.setChecked(self.config.get('show_notifications', True))
        form.addRow(self.cb_notifications)

        # Noise duration
        noise_label = QLabel('Калибровка шума (сек):')
        noise_row = QHBoxLayout()
        self.noise_slider = QSlider(Qt.Orientation.Horizontal)
        self.noise_slider.setRange(1, 5)
        self.noise_slider.setValue(self.config.get('noise_duration', 1))
        self.noise_val = QLabel(str(self.noise_slider.value()))
        self.noise_slider.valueChanged.connect(lambda v: self.noise_val.setText(str(v)))
        noise_row.addWidget(self.noise_slider)
        noise_row.addWidget(self.noise_val)
        form.addRow(noise_label, noise_row)

        layout.addLayout(form)
        layout.addStretch()

        # Buttons
        btn_row = QHBoxLayout()
        cancel = QPushButton('Отмена')
        cancel.setObjectName('cancelBtn')
        cancel.clicked.connect(self.reject)
        save = QPushButton('Сохранить')
        save.clicked.connect(self._save)
        btn_row.addWidget(cancel)
        btn_row.addWidget(save)
        layout.addLayout(btn_row)

    def _save(self):
        self.config['hotkey'] = self.hotkey_capture.get_hotkey()
        self.config['auto_capitalize'] = self.cb_capitalize.isChecked()
        self.config['add_space_after_period'] = self.cb_space.isChecked()
        self.config['show_notifications'] = self.cb_notifications.isChecked()
        self.config['noise_duration'] = self.noise_slider.value()
        self.accept()


# ─── Main Window ──────────────────────────────────────────────────────────────

class VoitextWindow(QMainWindow):
    """Compact always-on-top voice input widget."""

    def __init__(self):
        super().__init__()

        # --- Config ---
        self.config = self._load_config()

        # --- Window setup ---
        self.setWindowTitle('Voitext')
        self.setFixedSize(320, 130)
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # For window dragging
        self._drag_pos = None

        # --- State ---
        self._recording = False
        self._rec_thread: VoiceRecognitionThread | None = None
        self._current_hotkey = self.config.get('hotkey', HOTKEY)

        # --- UI ---
        _ensure_checkmark_icon()
        checkmark_path_css = str(CHECKMARK_PATH).replace('\\', '/')
        self.setStyleSheet(
            STYLESHEET.replace('CHECKMARK_PLACEHOLDER', checkmark_path_css)
        )
        self._build_ui()
        self._build_tray()

        # --- Hotkey ---
        self._hotkey = HotkeyBridge(self._current_hotkey)
        self._hotkey.triggered.connect(self._toggle_recording)
        self._hotkey.start()

        # --- Pulse animation timer ---
        self._pulse_timer = QTimer(self)
        self._pulse_timer.setInterval(600)
        self._pulse_timer.timeout.connect(self._pulse_tick)
        self._pulse_on = False

        # Position bottom-right of screen
        self._position_window()

    # ── UI construction ──────────────────────────────────────────────────

    def _build_ui(self):
        central = QWidget()
        central.setObjectName('centralWidget')
        self.setCentralWidget(central)

        root = QVBoxLayout(central)
        root.setContentsMargins(16, 12, 16, 12)
        root.setSpacing(8)

        # Top row: title + window control buttons
        top = QHBoxLayout()
        title = QLabel('VOITEXT')
        title.setObjectName('titleLabel')
        top.addWidget(title)
        top.addStretch()

        self.settings_btn = QPushButton('⚙')
        self.settings_btn.setObjectName('settingsButton')
        self.settings_btn.clicked.connect(self._open_settings)
        self.settings_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        top.addWidget(self.settings_btn)

        # Window Minimize and Close buttons
        self.min_btn = QPushButton('—')
        self.min_btn.setObjectName('winMinBtn')
        self.min_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.min_btn.clicked.connect(self.showMinimized)
        top.addWidget(self.min_btn)

        self.close_btn = QPushButton('✕')
        self.close_btn.setObjectName('winCloseBtn')
        self.close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.close_btn.clicked.connect(self._quit)
        top.addWidget(self.close_btn)

        root.addLayout(top)

        # Middle row: mic button + status + lang
        mid = QHBoxLayout()
        mid.setSpacing(12)

        self.mic_btn = QPushButton('🎙')
        self.mic_btn.setObjectName('micButton')
        self.mic_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.mic_btn.clicked.connect(self._toggle_recording)
        # Glow effect
        glow = QGraphicsDropShadowEffect(self.mic_btn)
        glow.setBlurRadius(20)
        glow.setColor(QColor(108, 99, 255, 120))
        glow.setOffset(0, 0)
        self.mic_btn.setGraphicsEffect(glow)
        self._mic_glow = glow
        mid.addWidget(self.mic_btn)

        # Status column
        status_col = QVBoxLayout()
        status_col.setSpacing(2)
        self.status_label = QLabel('Готово')
        self.status_label.setObjectName('statusLabel')
        status_col.addWidget(self.status_label)

        self.hotkey_label = QLabel(f'Хоткей: {self._current_hotkey.upper()}')
        self.hotkey_label.setObjectName('hotkeyHint')
        status_col.addWidget(self.hotkey_label)
        mid.addLayout(status_col)

        mid.addStretch()

        # Language combo
        self.lang_combo = QComboBox()
        self.lang_combo.setObjectName('langCombo')
        for name in LANGUAGES:
            self.lang_combo.addItem(name)
        # Set saved language
        saved_lang = self.config.get('language', 'ru-RU')
        for i, (name, code) in enumerate(LANGUAGES.items()):
            if code == saved_lang:
                self.lang_combo.setCurrentIndex(i)
                break
        self.lang_combo.currentIndexChanged.connect(self._on_lang_changed)
        mid.addWidget(self.lang_combo)

        root.addLayout(mid)

    def _build_tray(self):
        """Create system tray icon + menu."""
        # Create a simple tray icon programmatically
        pixmap = QPixmap(32, 32)
        pixmap.fill(QColor(0, 0, 0, 0))
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setBrush(QColor(108, 99, 255))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(2, 2, 28, 28)
        painter.setBrush(QColor(255, 255, 255))
        painter.drawEllipse(10, 6, 12, 12)
        painter.drawRoundedRect(13, 18, 6, 8, 2, 2)
        painter.end()

        icon = QIcon(pixmap)
        self.setWindowIcon(icon)

        self.tray = QSystemTrayIcon(icon, self)
        self.tray.setToolTip('Voitext — голосовой ввод')
        self.tray.activated.connect(self._on_tray_activated)

        menu = QMenu()
        menu.setStyleSheet("""
            QMenu {
                background: rgb(28, 26, 36);
                color: rgba(255, 255, 255, 0.85);
                border: 1px solid rgba(255, 255, 255, 0.10);
                border-radius: 8px;
                padding: 4px;
            }
            QMenu::item {
                padding: 6px 20px;
                border-radius: 4px;
            }
            QMenu::item:selected {
                background: rgba(108, 99, 255, 0.35);
            }
        """)

        act_toggle = QAction('🎙  Начать запись', self)
        act_toggle.triggered.connect(self._toggle_recording)
        self._tray_toggle_action = act_toggle
        menu.addAction(act_toggle)

        menu.addSeparator()

        act_show = QAction('📌  Показать окно', self)
        act_show.triggered.connect(self._show_window)
        menu.addAction(act_show)

        act_settings = QAction('⚙  Настройки', self)
        act_settings.triggered.connect(self._open_settings)
        menu.addAction(act_settings)

        menu.addSeparator()

        act_quit = QAction('✕  Выход', self)
        act_quit.triggered.connect(self._quit)
        menu.addAction(act_quit)

        self.tray.setContextMenu(menu)
        self.tray.show()

    def _position_window(self):
        """Place window at bottom-right of primary screen."""
        screen = QApplication.primaryScreen()
        if screen:
            geo = screen.availableGeometry()
            x = geo.right() - self.width() - 20
            y = geo.bottom() - self.height() - 20
            self.move(x, y)

    # ── Recording logic ──────────────────────────────────────────────────

    def _toggle_recording(self):
        if self._recording:
            self._stop_recording()
        else:
            self._start_recording()

    def _start_recording(self):
        if self._recording:
            return

        self._recording = True
        lang_code = list(LANGUAGES.values())[self.lang_combo.currentIndex()]
        noise_dur = self.config.get('noise_duration', 1)

        self._rec_thread = VoiceRecognitionThread(lang_code, noise_dur)
        self._rec_thread.text_recognized.connect(self._on_text_recognized)
        self._rec_thread.error_occurred.connect(self._on_error)
        self._rec_thread.status_changed.connect(self._on_status_changed)
        self._rec_thread.finished_recording.connect(self._on_finished)
        self._rec_thread.start()

        # UI updates
        self.mic_btn.setProperty('recording', 'true')
        self.mic_btn.setStyle(self.mic_btn.style())  # force re-style
        self._mic_glow.setColor(QColor(255, 80, 80, 140))
        self._pulse_timer.start()
        self._update_status('Слушаю...', '#FF6B6B')
        self._tray_toggle_action.setText('⏹  Остановить запись')

        # Tray notification
        if self.config.get('show_notifications', True):
            self.tray.showMessage('Voitext', 'Запись начата — говорите!',
                                  QSystemTrayIcon.MessageIcon.Information, 1500)

    def _stop_recording(self):
        if not self._recording:
            return

        self._recording = False
        if self._rec_thread:
            self._rec_thread.stop()
            # Don't block — the thread will emit finished_recording

        # UI updates
        self.mic_btn.setProperty('recording', 'false')
        self.mic_btn.setStyle(self.mic_btn.style())
        self._mic_glow.setColor(QColor(108, 99, 255, 120))
        self._pulse_timer.stop()
        self.mic_btn.setText('🎙')
        self._update_status('Готово', 'rgba(255,255,255,0.55)')
        self._tray_toggle_action.setText('🎙  Начать запись')

    def _on_text_recognized(self, text: str):
        """Process recognized text and insert it into the active field."""
        # Apply smart processing
        if SmartTextProcessor:
            proc = SmartTextProcessor(
                list(LANGUAGES.values())[self.lang_combo.currentIndex()]
            )
            text = proc.process(text, {
                'filter_noise': False,  # already filtered in thread
                'auto_capitalize': self.config.get('auto_capitalize', True),
                'add_space_after_period': self.config.get('add_space_after_period', True),
            })
        else:
            if self.config.get('auto_capitalize', True):
                text = self._basic_capitalize(text)

        # Insert via clipboard
        self._insert_via_clipboard(text)

        # Visual feedback
        short = text[:40] + ('...' if len(text) > 40 else '')
        self._update_status(f'✓ {short}', '#6C63FF')
        
        if self.config.get('show_notifications', True):
            self.tray.showMessage('Voitext', f'Вставлено: {short}',
                                  QSystemTrayIcon.MessageIcon.Information, 2000)

        # Reset status after delay
        QTimer.singleShot(3000, lambda: (
            self._update_status('Слушаю...', '#FF6B6B')
            if self._recording
            else self._update_status('Готово', 'rgba(255,255,255,0.55)')
        ))

    def _on_error(self, msg: str):
        self._update_status(f'⚠ {msg}', '#FF6B6B')
        if self.config.get('show_notifications', True):
            self.tray.showMessage('Voitext — Ошибка', msg,
                                  QSystemTrayIcon.MessageIcon.Critical, 3000)

    def _on_status_changed(self, status: str):
        status_map = {
            'listening':  ('Слушаю...', '#FF6B6B'),
            'processing': ('Обработка...', '#FFB347'),
        }
        label, color = status_map.get(status, ('Готово', 'rgba(255,255,255,0.55)'))
        self._update_status(label, color)

    def _on_finished(self):
        if self._recording:
            # Unexpected stop — restart
            self._recording = False
            self._update_status('Остановлено', 'rgba(255,255,255,0.55)')
            self.mic_btn.setProperty('recording', 'false')
            self.mic_btn.setStyle(self.mic_btn.style())
            self._mic_glow.setColor(QColor(108, 99, 255, 120))
            self._pulse_timer.stop()
            self.mic_btn.setText('🎙')
            self._tray_toggle_action.setText('🎙  Начать запись')

    # ── Text insertion ───────────────────────────────────────────────────

    @staticmethod
    def _insert_via_clipboard(text: str):
        """
        Insert text into the currently focused field using clipboard paste.
        Saves and restores the original clipboard content.
        """
        try:
            old_clip = pyperclip.paste()
        except Exception:
            old_clip = ''

        try:
            pyperclip.copy(text)
            time.sleep(0.05)
            keyboard.send('ctrl+v')
            time.sleep(0.10)
        finally:
            # Restore clipboard after a short delay
            def _restore():
                time.sleep(0.3)
                try:
                    pyperclip.copy(old_clip)
                except Exception:
                    pass
            threading.Thread(target=_restore, daemon=True).start()

    @staticmethod
    def _basic_capitalize(text: str) -> str:
        result = []
        cap = True
        for ch in text:
            if cap and ch.isalpha():
                result.append(ch.upper())
                cap = False
            else:
                result.append(ch)
                if ch in '.!?':
                    cap = True
        return ''.join(result)

    # ── UI helpers ───────────────────────────────────────────────────────

    def _update_status(self, text: str, color: str):
        self.status_label.setText(text)
        self.status_label.setStyleSheet(f'color: {color}; font-size: 11px;')

    def _pulse_tick(self):
        """Animate mic button between two emojis to show recording."""
        self._pulse_on = not self._pulse_on
        self.mic_btn.setText('⏺' if self._pulse_on else '🎙')

    def _on_lang_changed(self, index: int):
        code = list(LANGUAGES.values())[index]
        self.config['language'] = code
        self._save_config()

    def _open_settings(self):
        dlg = SettingsDialog(self.config, self)
        if dlg.exec():
            old_hotkey = self._current_hotkey
            self.config.update(dlg.config)
            self._save_config()

            # Re-register hotkey if changed
            new_hotkey = self.config.get('hotkey', HOTKEY)
            if new_hotkey != old_hotkey:
                self._hotkey.stop()
                self._current_hotkey = new_hotkey
                self._hotkey = HotkeyBridge(new_hotkey)
                self._hotkey.triggered.connect(self._toggle_recording)
                self._hotkey.start()
                self.hotkey_label.setText(f'Хоткей: {new_hotkey.upper()}')

    def _show_window(self):
        self.showNormal()
        self.activateWindow()
        self.raise_()

    def _on_tray_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            if self.isVisible() and not self.isMinimized():
                self.hide()
            else:
                self._show_window()

    def _quit(self):
        self._stop_recording()
        self._hotkey.stop()
        self.tray.hide()
        QApplication.quit()

    # ── Window dragging ──────────────────────────────────────────────────

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if self._drag_pos and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)
            event.accept()

    def mouseReleaseEvent(self, event):
        self._drag_pos = None

    def closeEvent(self, event):
        """Minimize to tray instead of closing."""
        event.ignore()
        self.hide()
        if self.config.get('show_notifications', True):
            self.tray.showMessage('Voitext', 'Свёрнуто в трей. Хоткей работает!',
                                  QSystemTrayIcon.MessageIcon.Information, 2000)

    # ── Config ───────────────────────────────────────────────────────────

    def _load_config(self) -> dict:
        if CONFIG_FILE.exists():
            try:
                return json.loads(CONFIG_FILE.read_text(encoding='utf-8'))
            except Exception:
                pass
        return {
            'language': 'ru-RU',
            'hotkey': HOTKEY,
            'noise_duration': 1,
            'auto_capitalize': True,
            'add_space_after_period': True,
            'show_notifications': True,
        }

    def _save_config(self):
        try:
            CONFIG_FILE.write_text(
                json.dumps(self.config, indent=2, ensure_ascii=False),
                encoding='utf-8',
            )
        except Exception as e:
            print(f'Config save error: {e}')


# ─── Entry point ──────────────────────────────────────────────────────────────

def main():
    from PyQt6.QtNetwork import QLocalServer, QLocalSocket
    
    app_name = 'VoitextSingleInstanceServer'
    
    # Try to connect to existing server
    socket = QLocalSocket()
    socket.connectToServer(app_name)
    if socket.waitForConnected(500):
        # Already running! Send a "show" message to restore the main window
        socket.write(b'show')
        socket.waitForBytesWritten(500)
        return # Exit secondary instance
        
    app = QApplication(sys.argv)
    app.setApplicationName('Voitext')
    app.setQuitOnLastWindowClosed(False)  # keep running in tray
 
    window = VoitextWindow()
    window.show()
 
    # Start local server to listen for secondary instances
    server = QLocalServer()
    server.removeServer(app_name) # clean up if left over
    if server.listen(app_name):
        def on_new_connection():
            client_socket = server.nextPendingConnection()
            if client_socket.waitForReadyRead(500):
                msg = client_socket.readAll().data().decode('utf-8')
                if msg == 'show':
                    window._show_window()
            client_socket.disconnectFromServer()
            
        server.newConnection.connect(on_new_connection)
 
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
