# Voitext - Как исправить ошибку при сборке EXE

## 🔴 Проблема
```
"pyinstaller" не является внутренней или внешней командой
```

## ✅ Решение (Выберите один способ)

---

## **Способ 1: Новый упрощённый скрипт (РЕКОМЕНДУЕТСЯ)**

Двойной клик на **`build_simple.bat`**

Этот скрипт:
- Автоматически создаёт виртуальное окружение
- Устанавливает зависимости
- Правильно активирует PyInstaller
- Выводит ошибки если что-то не работает

---

## **Способ 2: PowerShell скрипт**

Откройте PowerShell и выполните:
```powershell
# Перейти в папку Voitext
cd "d:\0\proect\Програмки\Voitext"

# Запустить скрипт
powershell -ExecutionPolicy Bypass -File build.ps1
```

Или просто скопируйте это и запустите в PowerShell:
```powershell
powershell -ExecutionPolicy Bypass -File "d:\0\proect\Програмки\Voitext\build.ps1"
```

---

## **Способ 3: Вручную через PowerShell**

```powershell
# 1. Перейти в папку
cd "d:\0\proect\Програмки\Voitext"

# 2. Создать виртуальное окружение (если нет)
python -m venv venv

# 3. Активировать
.\venv\Scripts\Activate.ps1

# 4. Установить зависимости
pip install -r requirements.txt

# 5. Установить PyInstaller
pip install --upgrade pyinstaller

# 6. Собрать EXE
python -m PyInstaller --onefile --windowed --name Voitext main.py

# 7. Готово! Найти в папке dist/
```

---

## **Способ 4: Полная переустановка (Ядерный вариант)**

Если ничего не помогает:

```powershell
# 1. Удалить старые папки
rmdir venv /s /q
rmdir dist /s /q
rmdir build /s /q

# 2. Перейти в папку
cd "d:\0\proect\Програмки\Voitext"

# 3. Создать новое окружение
python -m venv venv
.\venv\Scripts\Activate.ps1

# 4. Установить всё заново
pip install --upgrade pip
pip install -r requirements.txt
pip install --upgrade pyinstaller

# 5. Собрать
python -m PyInstaller --onefile --windowed --name Voitext main.py
```

---

## 📋 Проверочный список перед сборкой

- [ ] Python установлен: `python --version` (должно быть 3.8+)
- [ ] Находитесь в папке Voitext: `cd "d:\0\proect\Програмки\Voitext"`
- [ ] requirements.txt скачан: `pip install -r requirements.txt`
- [ ] PyInstaller установлен: `pip install --upgrade pyinstaller`

---

## 🔧 Что происходит при сборке

```
[1/5] Проверка Python ✓
[2/5] Виртуальное окружение ✓
[3/5] Установка зависимостей ✓
[4/5] Установка PyInstaller ✓
[5/5] Сборка исполняемого файла...
      (это может занять 2-3 минуты)
      
ГОТОВО! dist/Voitext.exe создан
```

---

## 🚀 После успешной сборки

```
dist/Voitext.exe  ← Готовый файл!
```

Просто двойной клик и программа запустится.

---

## ⚠️ Если всё ещё не работает

1. **Откройте PowerShell как администратор**
   - Правый клик на кнопке Start
   - Windows PowerShell (администратор)

2. **Выполните команду:**
   ```powershell
   powershell -ExecutionPolicy Bypass -File "d:\0\proект\Програмки\Voitext\build.ps1"
   ```

3. **Если Python не найден:**
   ```powershell
   # Переустановить Python с флагом "Add Python to PATH"
   # https://www.python.org/downloads/
   
   # Потом перезагрузить компьютер
   ```

4. **Если PyInstaller не устанавливается:**
   ```powershell
   pip install --upgrade pip setuptools wheel
   pip install --upgrade pyinstaller
   ```

---

## 💡 Альтернативный быстрый метод

Если не хочется разбираться со скриптами:

```powershell
# Скопируйте в PowerShell и нажмите Enter:

cd "d:\0\proект\Програмки\Voitext"; `
python -m venv venv; `
.\venv\Scripts\Activate.ps1; `
pip install -q -r requirements.txt; `
pip install --upgrade pyinstaller; `
python -m PyInstaller --onefile --windowed --name Voitext main.py

# Готово! Проверьте dist/Voitext.exe
```

---

## 📚 Файлы для сборки

Выбирайте один из них:

| Файл | Способ | Сложность |
|------|--------|----------|
| **build_simple.bat** | Двойной клик | ⭐ Легко |
| **build.ps1** | PowerShell скрипт | ⭐⭐ Средне |
| **build.py** | Python скрипт | ⭐⭐ Средне |
| **build.bat** | Batch скрипт | ⭐⭐ Средне |

**Рекомендация:** Начните с `build_simple.bat`

---

## ✅ Успешная сборка выглядит так:

```
[1/5] Checking Python... ✓
  Python 3.11.2
[2/5] Virtual environment... ✓
[3/5] Installing dependencies... ✓
[4/5] Installing PyInstaller... ✓
[5/5] Building executable...

<процесс сборки...>

========================================
✓ Build Complete!
========================================

Executable location:
  D:\0\proект\Програмки\Voitext\dist\Voitext.exe

File size:
  85,234,567 bytes

Next steps:
1. Run: dist\Voitext.exe
2. Or create shortcut on Desktop
3. Or share with others
```

---

## 🎉 Готово!

После успешной сборки у вас будет:
- ✅ `dist/Voitext.exe` - готовый исполняемый файл
- ✅ Не требует Python для запуска
- ✅ Работает на любой Windows
- ✅ Можно делиться с другими

---

**Дата:** май 2026  
**Версия:** 1.0.0
