from fastapi import Depends

from app.core.database import get_database
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schema import UserCreate, UserLogin
from app.services.auth_service import AuthService


async def register_user(user_in: UserCreate, db=Depends(get_database)):
    service = AuthService(UserRepository(db))
    return await service.register_user(user_in)


async def login_user(user_in: UserLogin, db=Depends(get_database)):
    service = AuthService(UserRepository(db))
    return await service.authenticate_user(user_in.email, user_in.password)
