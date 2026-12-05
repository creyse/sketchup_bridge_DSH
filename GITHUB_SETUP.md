# SketchUp Bridge — GitHub Ready

Репозиторий содержит готовый к публикации мост: подключение DeepSeek Harness к SketchUp 2026 через MCP.

## 📁 Структура репозитория

```
sketchup-bridge/
├── package.json           # DSH bundle manifest
├── cordis.patch.yml       # DSH bundle patch (MCP client row)
├── launcher.py            # Python MCP bridge launcher
├── skill.json             # DSH skill definition
├── docs/
│   └── DETAIL.md          # Детальная документация
├── locale/
│   ├── en.json            # Метаданные (англ)
│   └── ru.json            # Метаданные (рус)
├── icon.svg               # Иконка бандла
├── .gitignore
├── init-git.ps1           # Скрипт инициализации git
├── LICENSE                # MIT License
└── GITHUB_SETUP.md        # Этот файл
```

## 🚀 Как опубликовать на GitHub

### Вариант A — без git на машине (веб-интерфейс)

1. Создайте новый репозиторий на GitHub: [github.com/new](https://github.com/new), имя `sketchup-bridge`.
2. На странице репозитория нажмите **Add file → Upload files**.
3. Перетащите содержимое папки
   `C:\Users\Nikita M\Documents\deepseek-harness\default-workspace\skills\sketchup-bridge\`
   (или распакуйте `sketchup-bridge-github.zip` и залейте его содержимое).
4. Commit. README подтянется автоматически.

### Вариант B — через git

```powershell
cd "C:\Users\Nikita M\Documents\deepseek-harness\default-workspace\skills\sketchup-bridge"
git init
git add .
git commit -m "chore: initial sketchup-bridge

- DSH bundle with MCP client for sketchup-mcp2
- Connects DeepSeek Harness to a running SketchUp session"

git remote add origin https://github.com/yourname/sketchup-bridge.git
git branch -M main
git push -u origin main
```

## 📦 Что устанавливается в DSH

`package.json`, `cordis.patch.yml`, `launcher.py`, `docs/`, `locale/`, `icon.svg` — это DSH-бандл. Установка:

```
Plugins → Add plugin → Local directory → выбрать эту папку
```

После установки агент получает инструменты `mcp__sketchup__*` — проверка: вызвать `mcp__sketchup__get_version`.

## 🔧 Как использовать

1. Установите расширение sketchup-mcp2 в SketchUp 2026
2. Включите сервер: Extensions → MCP Server → Start Server
3. Установите бандл в DSH
4. Откройте модель .skp
5. В DSH вызовите `mcp__sketchup__get_version` — вернёт версии сервера и расширения

## 🎨 Иконка

`icon.svg` — простой SVG в стиле SketchUp, замените при желании (до 256 KiB, SVG/PNG/JPEG/WebP).
