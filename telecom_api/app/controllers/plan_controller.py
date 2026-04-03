class PlanController:
    def __init__(self, plan_service):
        self.plan_service = plan_service

    async def create_plan(self, data):
        return await self.plan_service.create_plan(data)

    async def get_plans(self):
        return await self.plan_service.get_plans()

    async def update_plan(self, plan_id, data):
        return await self.plan_service.update_plan(plan_id, data)

    async def delete_plan(self, plan_id):
        return await self.plan_service.delete_plan(plan_id)
