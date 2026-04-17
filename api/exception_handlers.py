"""Обработка ошибок для HTTP-маршрутов API (префиксы /auth, /tasks, /admin)."""

from fastapi import FastAPI, Request, status
from fastapi.encoders import jsonable_encoder
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

_API_PREFIXES = ("/auth", "/tasks", "/admin")


def _is_api_route_path(path: str) -> bool:
    return any(path == prefix or path.startswith(prefix + "/") for prefix in _API_PREFIXES)


def _validation_errors_body(exc: RequestValidationError) -> list[dict]:
    out: list[dict] = []
    for err in exc.errors():
        loc = err.get("loc")
        if isinstance(loc, tuple):
            loc = list(loc)
        out.append(
            {
                "loc": loc,
                "msg": err.get("msg"),
                "type": err.get("type"),
            }
        )
    return out


async def api_request_validation_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    if not _is_api_route_path(request.url.path):
        return await request_validation_exception_handler(request, exc)
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Ошибка валидации запроса",
            "errors": jsonable_encoder(_validation_errors_body(exc)),
        },
    )


async def api_integrity_handler(_request: Request, _exc: IntegrityError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={
            "detail": "Нарушение ограничений базы данных (например, дубликат записи)",
            "code": "integrity_error",
        },
    )


def register_api_exception_handlers(app: FastAPI) -> None:
    """Подключает обработчики, релевантные для роутеров API."""
    app.add_exception_handler(RequestValidationError, api_request_validation_handler)
    app.add_exception_handler(IntegrityError, api_integrity_handler)
