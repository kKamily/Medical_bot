# Telegram-бот для записи к врачу — МКДЦ

Телеграм-бот для автоматизации записи пациентов к специалистам Межрегионального Клинического Диагностического Центра (МКДЦ, Казань).

Реальный проект, разработанный по запросу медицинского учреждения.

---

## Возможности

- **Регистрация пациента** — через номер телефона и ФИО прямо в Telegram
- **Запись к врачу** — выбор специальности, конкретного специалиста и даты приёма
- **Просмотр записей** — список актуальных записей пациента
- **AI-ассистент** — ответы на медицинские вопросы через LLM (Mistral via OpenRouter)
- **FAQ** — часто задаваемые вопросы о клинике
- **Middleware авторизации** — доступ только для зарегистрированных пользователей
- **Логирование** — все действия пользователей и AI-ответы сохраняются в БД

---

## Стек технологий

| Компонент | Технология |
|---|---|
| Язык | Python 3.13 |
| Telegram-фреймворк | aiogram 3.x |
| База данных | PostgreSQL + SQLAlchemy (async) |
| AI-ассистент | OpenRouter API (Mistral) |
| Контейнеризация | Docker + Docker Compose |
| Переменные окружения | python-dotenv |

---

## Структура проекта

```
appointment_book/
├── core/
│   ├── db/
│   │   ├── database.py        # Подключение к БД, инициализация моделей
│   │   ├── models.py          # ORM-модели: User, Appointment, Specialist, FAQ, AILog
│   │   └── sql_queries.py     # Все запросы к базе данных
│   ├── dto/
│   │   ├── AppointmentDto.py  # DTO для записи к врачу
│   │   └── InlineKeyboardPair.py
│   ├── handlers/
│   │   ├── start.py           # Регистрация, главное меню
│   │   ├── booking.py         # Запись к специалисту (FSM)
│   │   ├── appointments.py    # Просмотр записей
│   │   ├── ask.py             # AI-ассистент (OpenRouter)
│   │   └── faq.py             # Часто задаваемые вопросы
│   ├── keyboards/
│   │   ├── main_menu.py       # Главное меню
│   │   └── markups.py         # Динамические клавиатуры
│   ├── middleware/
│   │   ├── auth_middleware.py     # Проверка регистрации пользователя
│   │   └── logging_middleware.py  # Логирование всех сообщений
│   ├── logger.py              # Настройка логгера
│   ├── states.py              # FSM-состояния
│   └── __main__.py            # Точка входа
├── .env.example               # Пример переменных окружения
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```

---

## Схема базы данных

- **users** — зарегистрированные пациенты (telegram_id, phone, full_name)
- **specialists** — врачи клиники
- **specialist_types** — специальности (терапевт, кардиолог и т.д.)
- **appointments** — записи пациентов к специалистам
- **faq** — вопросы и ответы о клинике
- **ai_logs** — история вопросов к AI-ассистенту

---

## Запуск через Docker

**1. Клонировать репозиторий**
```bash
git clone https://github.com/kKamily/tg-bot-mkdc.git
cd tg-bot-mkdc
```

**2. Создать `.env` из примера**
```bash
cp .env.example .env
```

Заполнить `.env`:
```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_DB=appointment
POSTGRES_HOST=host.docker.internal
POSTGRES_PORT=5433

BOT_TOKEN=your_telegram_bot_token
OPENAPI_KEY=your_openrouter_api_key
```

**3. Запустить**
```bash
docker-compose up --build
```

---

## Запуск локально (без Docker)

```bash
pip install -r requirements.txt
cp .env.example .env
# Заполнить .env своими ключами
python -m core
```

---

## Получение ключей

- **BOT_TOKEN** — создать бота через [@BotFather](https://t.me/BotFather) в Telegram
- **OPENAPI_KEY** — зарегистрироваться на [openrouter.ai](https://openrouter.ai) (есть бесплатный тариф)

---

## Автор

**Камиля Мухаметзанова**  
Разработано для МКДЦ (Межрегиональный Клинический Диагностический Центр, Казань)  
[GitHub](https://github.com/kKamily) · [Email](mailto:minsurovnakamilya@gmail.com)
