from fastapi import APIRouter, Depends

from app.controllers.sim_controller import SIMController
from app.core.database import get_database
from app.core.dependencies import get_current_user, require_role
from app.repositories.sim_repository import SIMRepository
from app.repositories.user_repository import UserRepository
from app.schemas.sim_schema import SIMCreate
from app.services.sim_service import SIMService

router = APIRouter()


def get_controller(db=Depends(get_database)) -> SIMController:
    service = SIMService(SIMRepository(db), UserRepository(db))
    return SIMController(service)


@router.post("/", dependencies=[Depends(require_role("agent", "admin"))])
async def activate_sim(
    data: SIMCreate,
    user=Depends(get_current_user),
    controller: SIMController = Depends(get_controller),
):
    return await controller.activate_sim(data, user["sub"])


@router.get("/my", dependencies=[Depends(require_role("customer", "admin"))])
async def my_sims(
    user=Depends(get_current_user),
    controller: SIMController = Depends(get_controller),
):
    return await controller.get_my_sims(user["sub"])


@router.put("/{sim_id}", dependencies=[Depends(require_role("admin"))])
async def suspend_sim(sim_id: str, controller: SIMController = Depends(get_controller)):
    return await controller.suspend_sim(sim_id)
