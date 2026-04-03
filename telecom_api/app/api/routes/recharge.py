from fastapi import APIRouter, Depends

from app.controllers.recharge_controller import RechargeController
from app.core.database import get_database
from app.core.dependencies import get_current_user, require_role
from app.repositories.plan_repository import PlanRepository
from app.repositories.recharge_repository import RechargeRepository
from app.repositories.sim_repository import SIMRepository
from app.schemas.recharge_schema import (
    RechargeCreate,
    RechargeRequestCreate,
    RechargeRequestDecision,
)
from app.services.recharge_service import RechargeService

router = APIRouter()


def get_controller(db=Depends(get_database)) -> RechargeController:
    service = RechargeService(
        RechargeRepository(db),
        SIMRepository(db),
        PlanRepository(db),
    )
    return RechargeController(service)


@router.post("/", dependencies=[Depends(require_role("customer", "admin"))])
async def recharge(
    data: RechargeCreate,
    user=Depends(get_current_user),
    controller: RechargeController = Depends(get_controller),
):
    return await controller.recharge(data, user)


@router.post("/request", dependencies=[Depends(require_role("customer", "admin"))])
async def request_recharge(
    data: RechargeRequestCreate,
    user=Depends(get_current_user),
    controller: RechargeController = Depends(get_controller),
):
    return await controller.request_recharge(data, user)


@router.get("/requests", dependencies=[Depends(require_role("customer", "admin"))])
async def get_requests(
    user=Depends(get_current_user),
    controller: RechargeController = Depends(get_controller),
):
    return await controller.list_requests(user)


@router.post("/requests/{request_id}/approve", dependencies=[Depends(require_role("admin"))])
async def approve_request(
    request_id: str,
    data: RechargeRequestDecision,
    user=Depends(get_current_user),
    controller: RechargeController = Depends(get_controller),
):
    return await controller.approve_request(request_id, user, data.admin_note)


@router.post("/requests/{request_id}/reject", dependencies=[Depends(require_role("admin"))])
async def reject_request(
    request_id: str,
    data: RechargeRequestDecision,
    user=Depends(get_current_user),
    controller: RechargeController = Depends(get_controller),
):
    return await controller.reject_request(request_id, user, data.admin_note)


@router.get("/{sim_id}", dependencies=[Depends(require_role("customer", "admin"))])
async def history(
    sim_id: str,
    user=Depends(get_current_user),
    controller: RechargeController = Depends(get_controller),
):
    return await controller.history(sim_id, user)
