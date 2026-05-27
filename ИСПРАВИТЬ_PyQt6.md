# Voitext - Исправление ошибки "No module named 'PyQt6'"

## 🔴 Ошибка
```
Failed to execute script 'main' due to unhandled exception: No module named 'PyQt6'
```

## ✅ Решение

Проблема: PyQt6 не был включен в EXE файл при сборке.

### Способ 1: Новый исправленный скрипт (РЕКОМЕНДУЕТСЯ)

**Двойной клик на `rebuild.bat`**

Этот скрипт:
1. Удаляет старые неправильные сборки
2. Переустанавливает все зависимости
3. Правильно включает PyQt6
4. Собирает исправленный EXE

---

### Способ 2: Вручную в PowerShell

```powershell
# 1. Перейти в папку
cd "d:\0\proect\Програмки\Voitext"

# 2. Удалить старые файлы
rmdir dist /s /q
rmdir build /s /q

# 3. Активировать окружение
.\venv\Scripts\Activate.ps1

# 4. Переустановить PyQt6
pip install --upgrade PyQt6

# 5. Собрать с правильными параметрами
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
    --collect-all=PyQt6 `
    main.py

# 6. Готово! dist\Voitext.exe
```

---

### Способ 3: Быстрая команда одной строкой

```powershell
cd "d:\0\proect\Програмки\Voitext"; rmdir dist build /s /q 2>$null; .\venv\Scripts\Activate.ps1; pip install --upgrade PyQt6; python -m PyInstaller --onefile --windowed --collect-all=PyQt6 --hidden-import=PyQt6 --hidden-import=PyQt6.QtCore --hidden-import=PyQt6.QtGui --hidden-import=PyQt6.QtWidgets --hidden-import=PyQt6.sip main.py
```

---

## 🔧 Что было исправлено

### Старая сборка ❌
- Не включал все подмодули PyQt6
- Пропускал --collect-all=PyQt6
- Результат: "No module named 'PyQt6'"

### Новая сборка ✅
- Включает все PyQt6 модули
- Добавляет --collect-all=PyQt6
- Переустанавливает зависимости
- Удаляет старые неправильные файлы

---

## 📋 Проверочный список

Перед сборкой убедитесь:
- [ ] PyQt6 установлен: `pip list | grep PyQt6`
- [ ] В папке есть venv: `dir venv`
- [ ] Python 3.8+: `python --version`
- [ ] Интернет подключен

---

## 🚀 Пошаговое решение

### Шаг 1: Удалить старые файлы
```powershell
cd "d:\0\proect\Програмки\Voitext"
rmdir dist /s /q
rmdir build /s /q
```

### Шаг 2: Переустановить PyQt6
```powershell
.\venv\Scripts\Activate.ps1
pip install --upgrade PyQt6
pip install --upgrade PyInstaller
```

### Шаг 3: Проверить импорты
```powershell
python -c "from PyQt6.QtWidgets import QApplication; print('OK')"
```

Если видите **"OK"** - можно собирать!

### Шаг 4: Собрать EXE
```powershell
# Используйте rebuild.bat
.\rebuild.bat

# Или команду:
python -m PyInstaller --onefile --windowed --collect-all=PyQt6 main.py
```

### Шаг 5: Тестировать
```powershell
.\dist\Voitext.exe
```

Должно открыться окно приложения!

---

## ❓ Если всё ещё не работает

### Признак: PyQt6 всё ещё не найден

**Решение:**
```powershell
# Полная переустановка
pip uninstall PyQt6 -y
pip install PyQt6==6.6.1
pip install --upgrade PyInstaller

# Пересборка
rmdir dist build /s /q
python -m PyInstaller --onefile --windowed --collect-all=PyQt6 main.py
```

### Признак: "PyInstaller не найден"

**Решение:**
```powershell
pip install --upgrade pyinstaller
python -m PyInstaller --version  # Проверить
```

### Признак: Ошибка при открытии EXE

**Решение:**
1. Закройте все окна Python
2. Перезагрузитесь
3. Пересоберите: `.\rebuild.bat`
4. Запустите: `dist\Voitext.exe`

---

## 🎯 Файлы для сборки

| Файл | Использование |
|------|---------------|
| **rebuild.bat** | ⭐ Для исправления ошибки PyQt6 |
| build_simple.bat | Обновлен с правильными параметрами |
| build.ps1 | PowerShell версия |
| voitext.spec | Обновлена с полными hidden imports |

---

## 🧪 Проверка перед запуском

```powershell
# Проверить что PyQt6 работает
python -c "
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import Qt
print('PyQt6: OK')
"

# Проверить другие модули
python -c "
import speech_recognition
import pynput
import pyaudio
print('All modules: OK')
"
```

Если все показывают **OK** - EXE должен работать!

---

## 📊 Размер файла

После правильной сборки:
- Размер: **80-120 МБ** (нормально)
- Время запуска: 2-5 секунд (первый раз медленнее)
- Требует: Windows 7+, без Python

---

## 🎉 Успешная сборка

Выглядит так:
```
[0/6] Cleaning old builds... ✓
[1/6] Checking Python... 3.11.2 ✓
[2/6] Virtual environment... ✓
[3/6] Installing dependencies... ✓
[4/6] Ensuring PyInstaller... ✓
[5/6] Verifying PyQt6... PyQt6 OK ✓
[6/6] Building executable...
<процесс сборки>

========================================
✓✓✓ BUILD SUCCESSFUL! ✓✓✓
========================================

Executable: dist\Voitext.exe
Size: 85234567 bytes
```

---

## 💡 Ключевой момент

**Главное отличие:**
- Старое: `pyinstaller main.py`
- Новое: `python -m PyInstaller --collect-all=PyQt6 main.py`

Флаг `--collect-all=PyQt6` критичен для включения всех файлов PyQt6!

---

## 🚀 Готово!

После успешной сборки:
1. ✅ `dist/Voitext.exe` готов
2. ✅ Запускается без ошибок
3. ✅ Работает PyQt6 интерфейс
4. ✅ Можно делиться с другими

---

**Дата:** май 2026  
**Версия:** 1.0.0 (исправлено)

Используйте **rebuild.bat** для пересборки!
