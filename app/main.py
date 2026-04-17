from contextlib import asynccontextmanager

from fastapi import FastAPI

from api import admin_router, auth_router, tasks_router
from api.exception_handlers import register_api_exception_handlers
from db.session import Base, SessionLocal, engine
from repositories.user_repository import UserRepository


def _seed_admin() -> None:
    db = SessionLocal()
    try:
        repo = UserRepository(db)
        if not repo.get_by_username("admin"):
            repo.create(
                email="admin@example.com",
                username="admin",
                phone="+7-900-000-00-00",
                password="Admin123",
                role="admin",
            )
    finally:
        db.close()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    _seed_admin()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title="Task Tracker API",
        version="1.0.0",
        lifespan=lifespan,
    )

    @app.get("/")
    def root():
        return {"message": "Task Tracker API is running"}

    app.include_router(auth_router)
    app.include_router(tasks_router)
    app.include_router(admin_router)
    register_api_exception_handlers(app)
    return app


app = create_app()
