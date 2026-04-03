from app.exceptions.custom_exceptions import NotFoundException
from app.utils.helpers import model_to_dict


class PlanService:
    def __init__(self, plan_repo):
        self.plan_repo = plan_repo

    async def create_plan(self, data):
        plan = await self.plan_repo.create(model_to_dict(data))
        return {"message": "Plan created", "plan": plan}

    async def get_plans(self):
        return await self.plan_repo.get_all()

    async def update_plan(self, plan_id: str, data):
        existing = await self.plan_repo.get_by_id(plan_id)
        if not existing:
            raise NotFoundException("Plan not found")
        updated = await self.plan_repo.update(plan_id, model_to_dict(data))
        return {"message": "Plan updated", "plan": updated}

    async def delete_plan(self, plan_id: str):
        existing = await self.plan_repo.get_by_id(plan_id)
        if not existing:
            raise NotFoundException("Plan not found")
        await self.plan_repo.delete(plan_id)
        return {"message": "Plan deleted"}
