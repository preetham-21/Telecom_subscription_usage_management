from fastapi import APIRouter, Depends

from app.controllers.plan_controller import PlanController
from app.core.database import get_database
from app.core.dependencies import require_role
from app.repositories.plan_repository import PlanRepository
from app.schemas.plan_schema import PlanCreate
from app.services.plan_service import PlanService

router = APIRouter()


def get_controller(db=Depends(get_database)) -> PlanController:
    return PlanController(PlanService(PlanRepository(db)))


@router.get("/")
async def get_plans(controller: PlanController = Depends(get_controller)):
    return await controller.get_plans()


@router.post("/", dependencies=[Depends(require_role("admin"))])
async def create_plan(
    data: PlanCreate,
    controller: PlanController = Depends(get_controller),
):
    return await controller.create_plan(data)


@router.put("/{plan_id}", dependencies=[Depends(require_role("admin"))])
async def update_plan(
    plan_id: str,
    data: PlanCreate,
    controller: PlanController = Depends(get_controller),
):
    return await controller.update_plan(plan_id, data)


@router.delete("/{plan_id}", dependencies=[Depends(require_role("admin"))])
async def delete_plan(plan_id: str, controller: PlanController = Depends(get_controller)):
    return await controller.delete_plan(plan_id)
