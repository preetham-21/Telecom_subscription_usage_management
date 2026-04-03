from fastapi import APIRouter, Depends

from app.core.database import get_database
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schema import UserCreate, UserLogin
from app.services.auth_service import AuthService

router = APIRouter()


def get_service(db=Depends(get_database)) -> AuthService:
    return AuthService(UserRepository(db))


@router.post("/register")
async def register(data: UserCreate, service: AuthService = Depends(get_service)):
    return await service.register_user(data)


@router.post("/login")
async def login(data: UserLogin, service: AuthService = Depends(get_service)):
    return await service.authenticate_user(data.email, data.password)
