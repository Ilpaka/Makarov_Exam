import redis

from config import get_settings


def create_redis_client() -> redis.Redis | None:
    try:
        client = redis.Redis.from_url(
            get_settings().redis_url,
            decode_responses=True,
        )
        client.ping()
        return client
    except Exception:
        return None


redis_client = create_redis_client()


def get_redis() -> redis.Redis | None:
    """Опциональный Redis для FastAPI Depends (None, если сервер недоступен)."""
    return redis_client
