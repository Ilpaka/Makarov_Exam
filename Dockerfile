FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY . .

# config.py требует файл .env: копируется из репозитория (см. .dockerignore); если его нет — минимальный шаблон
RUN if [ ! -f .env ]; then \
  printf '%s\n' \
    'DATABASE_URL=sqlite:///./app.db' \
    'SECRET_KEY=change_me_in_production' \
    'ALGORITHM=HS256' \
    'ACCESS_TOKEN_EXPIRE_MINUTES=60' \
    'REDIS_URL=redis://localhost:6379/0' \
    > .env; \
fi

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
