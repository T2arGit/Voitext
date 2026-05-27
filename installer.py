import sys
import os
import shutil
import subprocess
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QFileDialog, QProgressBar, QMessageBox, QCheckBox
)
from PyQt6.QtGui import QFont, QColor, QIcon, QPainter, QRadialGradient, QBrush
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QPointF, QRectF

class InstallThread(QThread):
    progress = pyqtSignal(int)
    status = pyqtSignal(str)
    finished_success = pyqtSignal()
    finished_error = pyqtSignal(str)

    def __init__(self, dest_dir: Path, create_desktop: bool, create_start: bool, create_startup: bool):
        super().__init__()
        self.dest_dir = dest_dir
        self.create_desktop = create_desktop
        self.create_start = create_start
        self.create_startup = create_startup

    def run(self):
        try:
            self.status.emit("Подготовка к установке...")
            self.progress.emit(10)
            
            # Create destination folder
            self.dest_dir.mkdir(parents=True, exist_ok=True)
            self.progress.emit(20)

            # Locate bundled executable
            # PyInstaller extracts bundled files to sys._MEIPASS
            base_path = Path(getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__))))
            exe_src = base_path / "Voitext.exe"
            
            if not exe_src.exists():
                # Fallback check in current folder during local testing
                exe_src = Path(__file__).parent / "dist" / "Voitext.exe"
                if not exe_src.exists():
                    exe_src = Path(__file__).parent / "Voitext.exe"

            if not exe_src.exists():
                raise FileNotFoundError("Файл Voitext.exe не найден в пакете установщика.")

            self.status.emit("Копирование файлов приложения...")
            exe_dest = self.dest_dir / "Voitext.exe"
            
            # Copy file
            shutil.copy2(exe_src, exe_dest)
            self.progress.emit(50)

            # Generate icon inside the destination directory for shortcuts
            self.status.emit("Создание ярлыков...")
            ico_dest = self.dest_dir / "voitext.ico"
            # Try to copy existing icon if bundled
            ico_src = base_path / "voitext.ico"
            if ico_src.exists():
                shutil.copy2(ico_src, ico_dest)
            
            self.progress.emit(60)

            # Shortcuts helper
            def create_lnk(target, link_path, icon=None):
                cmd = (
                    f"$WshShell = New-Object -ComObject WScript.Shell; "
                    f"$Shortcut = $WshShell.CreateShortcut('{link_path}'); "
                    f"$Shortcut.TargetPath = '{target}'; "
                    f"$Shortcut.WorkingDirectory = '{Path(target).parent}'; "
                )
                if icon and Path(icon).exists():
                    cmd += f"$Shortcut.IconLocation = '{icon}'; "
                cmd += "$Shortcut.Save()"
                subprocess.run(["powershell", "-Command", cmd], capture_output=True, shell=True)

            # Desktop Shortcut
            if self.create_desktop:
                desktop = Path(os.environ["USERPROFILE"]) / "Desktop"
                create_lnk(str(exe_dest), str(desktop / "Voitext.lnk"), str(ico_dest))

            self.progress.emit(75)

            # Start Menu Shortcut
            if self.create_start:
                start_menu = Path(os.environ["APPDATA"]) / "Microsoft" / "Windows" / "Start Menu" / "Programs"
                start_menu.mkdir(parents=True, exist_ok=True)
                create_lnk(str(exe_dest), str(start_menu / "Voitext.lnk"), str(ico_dest))

            self.progress.emit(85)

            # Startup shortcut
            if self.create_startup:
                # Add to startup folder or registry. Registry is more robust.
                cmd = (
                    f'reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" '
                    f'/v "Voitext" /t REG_SZ /d "\\"{exe_dest}\\"" /f'
                )
                subprocess.run(cmd, shell=True, capture_output=True)

            self.progress.emit(95)

            # Create an uninstaller script
            uninstaller = self.dest_dir / "uninstall.bat"
            uninstaller_content = (
                f'@echo off\n'
                f'title Удаление Voitext\n'
                f'echo Удаление Voitext...\n'
                f'taskkill /f /im Voitext.exe >nul 2>&1\n'
                f'reg delete "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v "Voitext" /f >nul 2>&1\n'
                f'del /f /q "{desktop / "Voitext.lnk"}" >nul 2>&1\n'
                f'del /f /q "{start_menu / "Voitext.lnk"}" >nul 2>&1\n'
                f'echo Приложение удалено. Пожалуйста, удалите эту папку вручную после закрытия консоли.\n'
                f'pause\n'
            )
            uninstaller.write_text(uninstaller_content, encoding='cp1251')

            self.progress.emit(100)
            self.finished_success.emit()

        except Exception as e:
            self.finished_error.emit(str(e))


class SetupWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Установка Voitext")
        self.setFixedSize(500, 380)
        self.setWindowFlags(Qt.WindowType.Window | Qt.WindowType.CustomizeWindowHint | Qt.WindowType.WindowCloseButtonHint)
        
        # Design system stylesheet matching Voitext app
        self.setStyleSheet("""
            QMainWindow {
                background-color: #12101A;
            }
            QWidget#central {
                background-color: #12101A;
            }
            QLabel {
                color: #FFFFFF;
                font-family: 'Segoe UI', sans-serif;
            }
            QLineEdit {
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.12);
                border-radius: 6px;
                padding: 8px 12px;
                color: #FFFFFF;
                font-size: 13px;
            }
            QLineEdit:focus {
                border-color: #6C63FF;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #786EFF, stop:1 #4834DF);
                border: none;
                border-radius: 6px;
                color: #FFFFFF;
                padding: 10px 24px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #8a82ff, stop:1 #5846f5);
            }
            QPushButton:pressed {
                background: #4834DF;
            }
            QPushButton#browseBtn {
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.12);
                color: #FFFFFF;
                padding: 8px 16px;
                font-weight: normal;
                font-size: 13px;
            }
            QPushButton#browseBtn:hover {
                background: rgba(255, 255, 255, 0.15);
            }
            QCheckBox {
                color: rgba(255, 255, 255, 0.8);
                font-size: 13px;
                spacing: 8px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 4px;
                border: 2px solid rgba(255, 255, 255, 0.3);
                background: rgba(255, 255, 255, 0.05);
            }
            QCheckBox::indicator:checked {
                background: #6C63FF;
                border-color: #6C63FF;
                image: url(CHECKMARK_PLACEHOLDER);
            }
            QProgressBar {
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 6px;
                background: rgba(255, 255, 255, 0.05);
                text-align: center;
                color: #FFFFFF;
                font-weight: bold;
            }
            QProgressBar::chunk {
                background-color: #6C63FF;
                border-radius: 5px;
            }
        """)

        # Generate checkmark for checkbox if needed
        self.checkmark_path = Path(__file__).parent / ".checkmark.png"
        self._ensure_checkmark()
        checkmark_css = str(self.checkmark_path).replace('\\', '/')
        self.setStyleSheet(self.styleSheet().replace("CHECKMARK_PLACEHOLDER", checkmark_css))

        self.init_ui()

    def _ensure_checkmark(self):
        if not self.checkmark_path.exists():
            pix = QPixmap(16, 16)
            pix.fill(QColor(0, 0, 0, 0))
            p = QPainter(pix)
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            p.setPen(QPen(QColor(255, 255, 255), 2.5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            p.drawLine(3, 8, 7, 12)
            p.drawLine(7, 12, 13, 4)
            p.end()
            pix.save(str(self.checkmark_path), "PNG")

    def init_ui(self):
        central = QWidget()
        central.setObjectName("central")
        self.setCentralWidget(central)

        self.layout = QVBoxLayout(central)
        self.layout.setContentsMargins(30, 30, 30, 30)
        self.layout.setSpacing(20)

        # Title / Welcome Screen
        self.title_label = QLabel("Установка Voitext")
        self.title_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        self.layout.addWidget(self.title_label)

        self.desc_label = QLabel(
            "Добро пожаловать в программу установки Voitext.\n"
            "Это приложение позволяет осуществлять голосовой ввод текста в любом поле системы."
        )
        self.desc_label.setFont(QFont("Segoe UI", 10))
        self.desc_label.setWordWrap(True)
        self.layout.addWidget(self.desc_label)

        # Destination Selection Widget
        self.dest_widget = QWidget()
        dest_layout = QVBoxLayout(self.dest_widget)
        dest_layout.setContentsMargins(0, 0, 0, 0)
        dest_layout.setSpacing(8)

        dest_title = QLabel("Папка установки:")
        dest_title.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        dest_layout.addWidget(dest_title)

        browse_row = QHBoxLayout()
        default_path = Path(os.environ["LOCALAPPDATA"]) / "Programs" / "Voitext"
        self.path_edit = QLineEdit(str(default_path))
        self.path_edit.setMinimumWidth(320)
        browse_row.addWidget(self.path_edit)

        self.browse_btn = QPushButton("Обзор...")
        self.browse_btn.setObjectName("browseBtn")
        self.browse_btn.clicked.connect(self.browse_folder)
        browse_row.addWidget(self.browse_btn)
        dest_layout.addLayout(browse_row)
        self.layout.addWidget(self.dest_widget)

        # Options checkboxes
        self.options_widget = QWidget()
        options_layout = QVBoxLayout(self.options_widget)
        options_layout.setContentsMargins(0, 0, 0, 0)
        options_layout.setSpacing(8)

        self.cb_desktop = QCheckBox("Создать ярлык на Рабочем столе")
        self.cb_desktop.setChecked(True)
        options_layout.addWidget(self.cb_desktop)

        self.cb_start = QCheckBox("Создать ярлык в меню Пуск")
        self.cb_start.setChecked(True)
        options_layout.addWidget(self.cb_start)

        self.cb_startup = QCheckBox("Запускать программу автоматически при старте Windows")
        self.cb_startup.setChecked(False)
        options_layout.addWidget(self.cb_startup)
        
        self.layout.addWidget(self.options_widget)

        # Progress bar (initially hidden)
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setHeight = 24
        self.layout.addWidget(self.progress_bar)

        # Bottom buttons
        self.btn_layout = QHBoxLayout()
        self.btn_layout.addStretch()

        self.cancel_btn = QPushButton("Отмена")
        self.cancel_btn.setObjectName("browseBtn")
        self.cancel_btn.clicked.connect(self.close)
        self.btn_layout.addWidget(self.cancel_btn)

        self.install_btn = QPushButton("Установить")
        self.install_btn.clicked.connect(self.start_installation)
        self.btn_layout.addWidget(self.install_btn)

        self.layout.addLayout(self.btn_layout)

    def browse_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Выберите папку для установки", self.path_edit.text())
        if folder:
            self.path_edit.setText(os.path.normpath(folder))

    def start_installation(self):
        # Hide options and path select
        self.dest_widget.setVisible(False)
        self.options_widget.setVisible(False)
        self.install_btn.setEnabled(False)
        self.cancel_btn.setEnabled(False)

        # Show progress
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.desc_label.setText("Пожалуйста, подождите, пока файлы копируются на ваш компьютер...")

        # Run thread
        self.thread = InstallThread(
            Path(self.path_edit.text()),
            self.cb_desktop.isChecked(),
            self.cb_start.isChecked(),
            self.cb_startup.isChecked()
        )
        self.thread.progress.connect(self.progress_bar.setValue)
        self.thread.status.connect(self.desc_label.setText)
        self.thread.finished_success.connect(self.installation_complete)
        self.thread.finished_error.connect(self.installation_failed)
        self.thread.start()

    def installation_complete(self):
        self.progress_bar.setVisible(False)
        self.title_label.setText("Установка завершена!")
        self.desc_label.setText("Программа Voitext успешно установлена на ваш компьютер.\n\nВы можете запустить её прямо сейчас.")
        
        # Add checkbox to launch app
        self.cb_launch = QCheckBox("Запустить Voitext сейчас")
        self.cb_launch.setChecked(True)
        self.layout.insertWidget(3, self.cb_launch)

        # Swap button to Finish
        self.install_btn.setText("Готово")
        self.install_btn.setEnabled(True)
        self.install_btn.clicked.disconnect()
        self.install_btn.clicked.connect(self.finish_installer)

        self.cancel_btn.setVisible(False)

    def installation_failed(self, error_msg):
        self.progress_bar.setVisible(False)
        self.title_label.setText("Ошибка установки")
        self.desc_label.setText(f"Произошла ошибка во время установки:\n\n{error_msg}")
        self.install_btn.setText("Закрыть")
        self.install_btn.setEnabled(True)
        self.install_btn.clicked.disconnect()
        self.install_btn.clicked.connect(self.close)

    def finish_installer(self):
        if hasattr(self, 'cb_launch') and self.cb_launch.isChecked():
            exe_dest = Path(self.path_edit.text()) / "Voitext.exe"
            if exe_dest.exists():
                subprocess.Popen([str(exe_dest)], creationflags=subprocess.CREATE_NEW_CONSOLE)
        self.close()


if __name__ == "__main__":
    from PyQt6.QtGui import QPixmap, QPen
    app = QApplication(sys.argv)
    window = SetupWindow()
    window.show()
    sys.exit(app.exec())
