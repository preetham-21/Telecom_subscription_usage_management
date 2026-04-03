from fastapi import APIRouter, Depends

from app.controllers.usage_controller import UsageController
from app.core.database import get_database
from app.core.dependencies import require_role
from app.repositories.sim_repository import SIMRepository
from app.repositories.usage_repository import UsageRepository
from app.schemas.usage_schema import UsageCreate
from app.services.usage_service import UsageService

router = APIRouter()


def get_controller(db=Depends(get_database)) -> UsageController:
    service = UsageService(UsageRepository(db), SIMRepository(db))
    return UsageController(service)


@router.post("/", dependencies=[Depends(require_role("admin"))])
async def update_usage(
    data: UsageCreate,
    controller: UsageController = Depends(get_controller),
):
    return await controller.update_usage(data)


@router.get("/{sim_id}", dependencies=[Depends(require_role("customer", "admin"))])
async def get_usage(sim_id: str, controller: UsageController = Depends(get_controller)):
    return await controller.get_usage(sim_id)
