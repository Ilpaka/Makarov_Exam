from typing import List

from fastapi import APIRouter, Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from core.security import create_access_token
from db.session import Base, SessionLocal, engine
from dependencies import get_current_admin, get_current_user, get_db
from repositories.user_repository import UserRepository
from schemas import (
    LoginResponse,
    RegisterRequest,
    TaskCreate,
    TaskOut,
    TaskUpdate,
    UserOut,
)
from models import User
from services import AuthService, TaskService

# ==========================================================
# ROUTERS
# ==========================================================

auth_router = APIRouter(prefix="/auth", tags=["Auth"])
tasks_router = APIRouter(prefix="/tasks", tags=["Tasks"])
admin_router = APIRouter(prefix="/admin", tags=["Admin"])


@auth_router.post("/register", response_model=UserOut, status_code=201)
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.register_user(data)


@auth_router.post("/login", response_model=LoginResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    service = AuthService(db)
    user = service.authenticate_user(form_data.username, form_data.password)

    if not user:
        raise HTTPException(status_code=401, detail="Неверный логин или пароль")

    token = create_access_token(
        {
            "sub": str(user.id),
            "role": user.role,
            "username": user.username,
        }
    )

    return {"access_token": token, "token_type": "bearer"}


@auth_router.get("/me", response_model=UserOut)
def me(current_user: User = Depends(get_current_user)):
    return current_user


@tasks_router.post("/", response_model=TaskOut, status_code=201)
def create_task(
    data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    return service.create_task(current_user.id, data)


@tasks_router.get("/", response_model=List[TaskOut])
def list_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    return service.list_tasks(current_user.id)


@tasks_router.get("/{task_id}", response_model=TaskOut)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    return service.get_task_for_user(task_id, current_user)


@tasks_router.patch("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    return service.update_task(task_id, data, current_user)


@tasks_router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    service.delete_task(task_id, current_user)
    return {"message": "Задача удалена"}


@admin_router.get("/users", response_model=List[UserOut])
def list_users(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_admin),
):
    return UserRepository(db).list_all()


# ==========================================================
# APP
# ==========================================================

app = FastAPI(title="Task Tracker API", version="1.0.0")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        repo = UserRepository(db)
        admin = repo.get_by_username("admin")
        if not admin:
            repo.create(
                email="admin@example.com",
                username="admin",
                phone="+7-900-000-00-00",
                password="Admin123",
                role="admin",
            )
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "Task Tracker API is running"}


app.include_router(auth_router)
app.include_router(tasks_router)
app.include_router(admin_router)
