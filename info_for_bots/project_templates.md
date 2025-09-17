# 📦 PROJECT_TEMPLATES.md

## 🔹 1. lubaskinc0de / tactic  
🔗 [github.com/lubaskinc0de/tactic](https://github.com/lubaskinc0de/tactic)  
- **Стек**: Python, aiogram 3, aiogram-dialog, PostgreSQL, Redis, Docker  
- **Структура**: чистая архитектура — слои `handlers`, `services`, `models`, `db`, `config`  
- **Фишки**: docker-compose, alembic миграции, кэширование в Redis, диалоговые окна  
- **Что взять**: докеризацию, модульность, подход к структуре БД и миграциям  

---

## 🔹 2. veenrokdalv / aiogram-telegram-bot-template  
🔗 [github.com/veenrokdalv/aiogram-telegram-bot-template](https://github.com/veenrokdalv/aiogram-telegram-bot-template)  
- **Стек**: Python, aiogram 3  
- **Структура**: папки `handlers`, `middlewares`, `keyboards`, `utils` + `.env`  
- **Фишки**: встроенный throttling, логирование, защита от спама, пример middleware  
- **Что взять**: структуру проекта, конфигурацию через `.env`, систему middleware  

---

## 🔹 3. tikhomirovv / gpt-bot  
🔗 [github.com/tikhomirovv/gpt-bot](https://github.com/tikhomirovv/gpt-bot)  
- **Стек**: Node.js, TypeScript, OpenAI API  
- **Структура**: хранение контекста диалога, поддержка голосовых сообщений  
- **Фишки**: интеграция LLM (ChatGPT), форматирование ответов, работа с аудио  
- **Что взять**: как работать с контекстом переписки, поддержка разных типов данных (текст/голос), UX решений  

---

## 🔹 4. timurkaff / Telegram-bot-Google-Gemini-Ai  
🔗 [github.com/timurkaff/Telegram-bot-Google-Gemini-Ai](https://github.com/timurkaff/Telegram-bot-Google-Gemini-Ai)  
- **Стек**: Node.js, Telegraf, Google Gemini API  
- **Структура**: работа с документами, изображениями, аудио  
- **Фишки**: универсальный бот с мультимодальными запросами  
- **Что взять**: примеры интеграции нейросети для разных типов контента (PDF, фото, голос)  

---

# 📂 Рекомендуемая структура проекта
```
project_root/
│
├── bot.py              # Точка входа
├── config.py           # Конфигурация (лучше через Pydantic Settings)
├── requirements.txt    # Зависимости
├── .env                # Переменные окружения
│
├── handlers/           # Обработчики команд и сообщений
│   ├── start.py
│   ├── search.py
│   ├── favorites.py
│   └── __init__.py
│
├── keyboards/          # Inline и reply клавиатуры
│   ├── common.py
│   └── __init__.py
│
├── services/           # Бизнес-логика
│   ├── marketplace_api.py
│   ├── product_parser.py
│   └── __init__.py
│
├── db/                 # Работа с базой данных
│   ├── models.py
│   ├── crud.py
│   └── __init__.py
│
├── utils/              # Вспомогательные функции
│   ├── logger.py
│   ├── cache.py
│   └── __init__.py
│
└── tests/              # Тесты (pytest)
    └── test_search.py
```

---

# 📌 Итог: как использовать
1. Определи **базовый каркас** (лучше взять tactic или aiogram-template).  
2. Подключи **фишки нейросетей** (пример из gpt-bot или Gemini-bot).  
3. Для своего проекта — **оставь Python и aiogram** как основу, но добавь модуль LLM как отдельный сервис (по аналогии с gpt-bot).  
4. Используй предложенную структуру папок, чтобы держать проект в порядке и легко подключать новых участников.

