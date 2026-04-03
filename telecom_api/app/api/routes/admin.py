from fastapi import APIRouter, Depends

from app.controllers.admin_controller import AdminController
from app.core.database import get_database
from app.core.dependencies import require_role
from app.repositories.plan_repository import PlanRepository
from app.repositories.recharge_repository import RechargeRepository
from app.repositories.sim_repository import SIMRepository
from app.repositories.user_repository import UserRepository
from app.repositories.usage_repository import UsageRepository
from app.services.admin_service import AdminService

router = APIRouter()


def get_controller(db=Depends(get_database)) -> AdminController:
    service = AdminService(
        UserRepository(db),
        SIMRepository(db),
        PlanRepository(db),
        UsageRepository(db),
        RechargeRepository(db),
    )
    return AdminController(service)


@router.get("/users", dependencies=[Depends(require_role("admin"))])
async def get_users(controller: AdminController = Depends(get_controller)):
    return await controller.get_users()


@router.get("/overview", dependencies=[Depends(require_role("admin"))])
async def get_overview(controller: AdminController = Depends(get_controller)):
    return await controller.get_overview()


@router.delete("/users/{user_id}", dependencies=[Depends(require_role("admin"))])
async def delete_user(user_id: str, controller: AdminController = Depends(get_controller)):
    return await controller.delete_user(user_id)
