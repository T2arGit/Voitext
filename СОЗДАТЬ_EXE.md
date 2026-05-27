# Voitext - Инструкция по созданию EXE файла

## 🚀 Быстрое создание (1 минута)

### Способ 1: Автоматический (Рекомендуется)

**Шаг 1:** Двойной клик на `build.bat`
```
Voitext/
└── build.bat  ← Дважды кликните здесь
```

**Шаг 2:** Ждите завершения
```
[1/4] PyInstaller найден
[2/4] Виртуальное окружение активировано
[3/4] Сборка исполняемого файла...
[4/4] Построение завершено!
```

**Шаг 3:** Запустите EXE
```
Voitext/dist/Voitext.exe  ← Двойной клик
```

---

## 📦 Что происходит при сборке

1. **PyInstaller** анализирует код
2. **Включает** все зависимости Python
3. **Комбинирует** в один файл
4. **Создает** `dist/Voitext.exe` (~80 МБ)

**Результат:** Исполняемый файл, работающий БЕЗ Python!

---

## 🎯 После сборки

### Запуск программы
```
dist/Voitext.exe  ← Просто двойной клик, всё работает
```

### Создание ярлыка на Рабочем столе

**Способ 1: Вручную**
1. Правый клик на Рабочем столе → Создать → Ярлык
2. Путь: `C:\путь\к\Voitext\dist\Voitext.exe`
3. Имя: `Voitext`
4. Создать

**Способ 2: Через PowerShell** (скопируй в PowerShell)
```powershell
$Desktop = [System.Environment]::GetFolderPath([System.Environment+SpecialFolder]::Desktop)
$Target = "$PSScriptRoot\dist\Voitext.exe"
$Shortcut = (New-Object -ComObject WScript.Shell).CreateShortcut("$Desktop\Voitext.lnk")
$Shortcut.TargetPath = $Target
$Shortcut.Save()
Write-Host "Ярлык создан на Рабочем столе"
```

---

## 🔧 Способ 2: Вручную (если build.bat не работает)

```powershell
# 1. Установить PyInstaller
pip install pyinstaller

# 2. Активировать окружение
venv\Scripts\activate

# 3. Собрать EXE
python build.py

# 4. Результат в dist/Voitext.exe
```

---

## ⚠️ Решение проблем

| Проблема | Решение |
|----------|---------|
| **build.bat не работает** | Откройте PowerShell как администратор, затем запустите `build.bat` |
| **"PyInstaller not found"** | Установите: `pip install pyinstaller` |
| **EXE большой файл (80 МБ)** | Нормально! Включает весь Python и зависимости |
| **EXE медленно запускается** | Первый запуск может быть медленным, потом быстрее |
| **Ошибка при запуске EXE** | Убедитесь что установлены зависимости: `pip install -r requirements.txt` |

---

## 📋 Проверочный список

- [ ] `build.bat` находится в папке Voitext
- [ ] Установлены зависимости: `pip install -r requirements.txt`
- [ ] Python версия 3.8+: `python --version`
- [ ] Интернет подключен (для загрузки PyInstaller)
- [ ] Уголок экрана пустой (запущен build.bat)

---

## 🚀 Все готово!

### Готовое решение:

✅ `dist/Voitext.exe` - готовый исполняемый файл  
✅ Работает БЕЗ Python  
✅ Работает на любой Windows  
✅ Просто передавайте файл другим  

---

## 💡 Полезные операции

### Поделиться программой
```
Скопируйте dist/Voitext.exe
Отправьте другому пользователю
Он двойным кликом запустит
```

### Установить в Program Files
```powershell
# Создать папку
New-Item -Path "C:\Program Files\Voitext" -ItemType Directory -Force

# Скопировать EXE
Copy-Item "dist\Voitext.exe" "C:\Program Files\Voitext\"

# Создать ярлык (см. выше)
```

### Запустить из любой папки
```powershell
# Добавить в PATH:
# Параметры → Система → Доп. параметры системы
# Переменные среды → Добавить
# C:\Program Files\Voitext

# Потом в любой папке:
voitext
```

---

## 📊 Размер файла

| Компонент | Размер |
|-----------|--------|
| Python runtime | ~40 МБ |
| Зависимости | ~30 МБ |
| Приложение | ~5 МБ |
| **Итого** | **~80 МБ** |

**Это нормально!** Первый запуск медленнее, потом быстрее.

---

## 🎓 Что дальше

1. ✅ Запустил `build.bat`
2. ✅ Получил `dist/Voitext.exe`
3. ✅ Создал ярлык на Рабочем столе
4. ✅ Запустил двойным кликом
5. ✅ Использую без Python!

**Готово!** 🎉

---

## 🆘 Последняя помощь

Если всё ещё не работает:

1. **Проверка**: `python --version` (нужна 3.8+)
2. **Переустановка**: `pip install -r requirements.txt`
3. **Пересборка**: Удалить папку `dist/`, запустить `build.bat` снова
4. **Мануально**: `python build.py` вместо `build.bat`
5. **Прямая команда**: 
   ```powershell
   pyinstaller --onefile --windowed main.py
   ```

---

**Версия:** 1.0.0  
**Дата обновления:** май 2026
