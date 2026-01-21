from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.db import create_db_and_tables
from src.models.users import auth_backend, fastapi_users
from src.models.user_schemas import UserCreate, UserUpdate, UserRead
from src.routers import book_router
@asynccontextmanager
async def lifespan(fapi: FastAPI):
    await create_db_and_tables()
    yield

fapp = FastAPI(lifespan=lifespan)


fapp.include_router(fastapi_users.get_auth_router(auth_backend), prefix='/auth/jwt', tags=["auth"])
fapp.include_router(fastapi_users.get_register_router(UserRead, UserCreate), prefix="/auth", tags=["auth"])
fapp.include_router(fastapi_users.get_reset_password_router(), prefix="/auth", tags=["auth"])
fapp.include_router(fastapi_users.get_verify_router(UserRead), prefix="/auth", tags=["auth"])
fapp.include_router(fastapi_users.get_users_router(UserRead, UserUpdate), prefix="/users", tags=["users"])

fapp.include_router(book_router.router)