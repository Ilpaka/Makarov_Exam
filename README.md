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

Тут всё из процесса, в основном Swagger (`/docs`). Файлы переименованы в `readme-NN.png`, чтобы превью и GitHub не ломались на кириллице и пробелах в путях.

![обзор /docs](README_assets/readme-01.png)

![ещё /docs](README_assets/readme-02.png)

![ещё /docs](README_assets/readme-03.png)

![ещё /docs](README_assets/readme-04.png)

![ещё /docs](README_assets/readme-05.png)

![ещё /docs](README_assets/readme-06.png)

![ещё /docs](README_assets/readme-07.png)

![ещё /docs](README_assets/readme-08.png)

![ещё /docs](README_assets/readme-09.png)

![ещё /docs](README_assets/readme-10.png)

![ещё /docs](README_assets/readme-11.png)

![ещё /docs](README_assets/readme-12.png)

![ещё /docs](README_assets/readme-13.png)

![ещё /docs](README_assets/readme-14.png)

![ещё /docs](README_assets/readme-15.png)

![ещё /docs](README_assets/readme-16.png)
