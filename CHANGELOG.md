# Changelog

## [Unreleased]

### Fixed

- Restore guest back and sign-up navigation from inline buttons.
- Preserve Alice mode and its selected model after reloading stored state.
- Fix Alice mode import on case-sensitive filesystems and avoid a music API call at startup.
- Keep YandexGPT HTTP calls off the async message loop and bound connection and read waits.
- Remove unused web diagnostics from the Mini App. This does not make the canary safe for public deployment.

- Verify Telegram Mini App sessions before serving private profiles or accepting settings updates. Restrict static serving to application assets.

Fixed with assistance from ChatGPT Dots.


Все заметные изменения проекта APAS будут задокументированы в этом файле.

Формат основан на [Keep a Changelog](https://keepachangelog.com/ru/1.1.0/),
версионирование — по [Semantic Versioning](https://semver.org/lang/ru/).

## [0.1.0-canary] — 2026-08-02

> Первая публичная версия с открытым исходным кодом.
> Статус: **CANARY** — крайне нестабильная, публикуется в ознакомительных целях.

### Добавлено (v0.1.0-canary)

- Публичный репозиторий с полным исходным кодом экосистемы APAS.
- Лицензия MIT.
- Документация: подробный README, архитектура, два полных отчёта аудита,
  перечень известных проблем и ограничений (docs/).
- `.gitignore` — секреты, пользовательские данные и артефакты сборки исключены
  из репозитория.
- `.env.example` и `config.example.json` — шаблоны конфигурации.
- Очистка репозитория от кеша и сборочного мусора:
  - удалён `.venv` (Windows-окружение Python 3.14, ~396 МБ);
  - удалены `build/` (PyInstaller ~44 МБ, CMake/Qt ~182 МБ);
  - удалены кеши IDE (`.vs` ~4,4 МБ, `.idea`, `.vscode`);
  - удалены все `__pycache__` и `.pyc`.

### Известные проблемы v0.1 (подробно — docs/KNOWN-ISSUES.md)

- **Безопасность:** бот и Mini App не готовы к публичной эксплуатации;
  секреты, найденные при аудите, рекомендуется отозвать и перевыпустить.
- **Mini App:** отсутствует проверка Telegram `initData`, открытый `/api/debug`,
  CORS для произвольных доменов, нет авторизации по `user_id`.
- **Система отчётов:** сломана маршрутизация callback-кнопок
  (`report_` перехватывает `report_detail_`), `is_guest_mode()` вызывается
  без аргумента (TypeError), детальный просмотр и смена статусов недоступны.
- **Генерация изображений:** команда `/image` не зарегистрирована в
  `main.py`, используется deprecated SDK `google-generativeai` и устаревшие
  модули Vertex AI.
- **ИИ-модели:** часть моделей Groq и Gemini отключена провайдерами,
  `YandexGPT 4` отсутствует в актуальном каталоге.
- **Дублирование кода:** общие функции (reports, points, users_data)
  реализованы в нескольких файлах.
- **Данные:** JSON-хранилища без блокировок и миграций; чаты сохраняются
  открытым текстом; «удаление профиля» не удаляет связанные данные.

### Аудиты

- **Аудит №1** — DeepSeek V4 Flash (Max) в OpenCode Desktop → `docs/AUDIT-01-deepseek.md`
- **Аудит №2** — ChatGPT Codex (GPT-5.6 Sol High) + Codex Security → `docs/AUDIT-02-codex.md`

### Архитектурные решения v0.1

- Хранение состояния — JSON-файлы в `data/` (без БД).
- Несколько ИИ-провайдеров: Groq, Gemini, YandexGPT, Vertex AI (Imagen).
- Потоковая генерация ответов только для Groq.
- Telegram Mini App на Flask (деплой на Render/Heroku).
- Десктопный мост «APAS Connect» (Python/tkinter и Qt/C++ ремейк).
