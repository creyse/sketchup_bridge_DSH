# SketchUp Bridge

Подключение DeepSeek Harness к SketchUp 2026 через MCP-сервер sketchup-mcp2.

## Что это

Бандл-мост: агент получает инструменты `mcp__sketchup__*` (Ruby API SketchUp через MCP),
а через него — доступ к LayOut-документам (их Ruby API живёт внутри SketchUp).

## Требования

- SketchUp 2026 с установленным расширением [sketchup-mcp2](https://github.com/zinin/sketchup-mcp2)
  (Extensions → Extension Manager → Install Extension)
- Запущенный сервер: Extensions → MCP Server → Start Server
- Python-пакеты сервера в `%LOCALAPPDATA%\SuMCP\pylibs`
- Токен читается автоматически из `%APPDATA%\MCPforSketchUp\auth_token` (в пакете не хранится)

## Установка

```
Plugins → Add plugin → Local directory → выбрать эту папку
```

или:

```bash
dsh plugin install ./sketchup-bridge
```

## Проверка подключения

В сессии DSH вызовите `mcp__sketchup__get_version` — вернёт версии Python-сервера
и расширения. Также доступны `get_model_info`, `list_components`,
`get_viewport_screenshot`, `eval_ruby` и другие инструменты моста.

## Ограничения

- SketchUp должен быть запущен с включённым сервером; в автономном режиме ничего не работает
- Длины — миллиметры, углы — градусы
- Правки компонента, вставленного более одного раза, сервер отклоняет
- `eval_ruby` по умолчанию включён (полный доступ к Ruby внутри SketchUp);
  можно отключить в настройках расширения — тогда часть инструментов (и LayOut) перестанет работать

## Лицензия

MIT — см. [LICENSE](LICENSE).
