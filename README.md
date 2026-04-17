# Makarov Exam

Бэкенд для таск-трекера на **FastAPI**: регистрация, логин с JWT, CRUD по задачам и админский список юзеров

## Структура проекта

```
.
├── app/              # точка входа FastAPI, lifespan, сид админа
├── api/              # роуты: auth, tasks, admin + обработка ошибок
├── core/             # JWT, Redis-клиент
├── db/               # SQLAlchemy engine/session
├── models/           # User, Task
├── schemas/          # Pydantic-схемы
├── repositories/     # работа с БД
├── services/         # бизнес-логика
├── dependencies.py   # Depends: текущий юзер, админ, сессия
├── config.py         # настройки из .env
├── main.py           # uvicorn entry (удобно гонять локально)
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README_assets/    # скрины из Swagger / тестов
```

## Как запустить

**Важно:** без файла `.env` в корне приложение из `config.py`

```
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=любой_секрет_для_учёбы
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
REDIS_URL=redis://localhost:6379/0
```

### Docker

```bash
docker compose up --build
```

Сервис на `http://localhost:8000`, доки — `/docs`.

При первом старте создаётся админ (если ещё нет): логин `admin`, пароль `Admin123` (для зачёта/демо, в проде так не делай).

## Основные маршруты

| Метод | Путь | Что делает |
|--------|------|--------------|
| GET | `/` | Проверка, что API живой |
| POST | `/auth/register` | Регистрация |
| POST | `/auth/login` | Логин (form: username, password) → `access_token` |
| GET | `/auth/me` | Текущий пользователь (нужен Bearer) |
| POST | `/tasks/` | Создать задачу |
| GET | `/tasks/` | Список своих задач |
| GET | `/tasks/{task_id}` | Одна задача |
| PATCH | `/tasks/{task_id}` | Обновить |
| DELETE | `/tasks/{task_id}` | Удалить |
| GET | `/admin/users` | Все пользователи (только роль admin) |


## Скриншоты

Тут просто всё, что снимал в процессе — в основном Swagger (`/docs`), поглядывать удобно.

![обзор /docs](README_assets/Снимок экрана 2026-04-17 в 14.54.24.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.54.33.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.57.14.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.57.43.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.57.49.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.58.07.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.58.13.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.58.27.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.58.38.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.58.57.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.59.07.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.59.27.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.59.42.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 14.59.59.png)

![ещё /docs](README_assets/Снимок экрана 2026-04-17 в 15.00.09.png)
