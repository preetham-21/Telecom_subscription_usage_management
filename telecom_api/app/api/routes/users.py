from fastapi import APIRouter, Depends

from app.controllers.user_controller import UserController
from app.core.database import get_database
from app.core.dependencies import require_role
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService

router = APIRouter()


def get_controller(db=Depends(get_database)) -> UserController:
    return UserController(UserService(UserRepository(db)))


@router.get("/", dependencies=[Depends(require_role("admin"))])
async def get_users(controller: UserController = Depends(get_controller)):
    return await controller.get_users()


@router.delete("/{user_id}", dependencies=[Depends(require_role("admin"))])
async def delete_user(user_id: str, controller: UserController = Depends(get_controller)):
    return await controller.delete_user(user_id)
