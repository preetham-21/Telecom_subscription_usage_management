class UsageController:
    def __init__(self, usage_service):
        self.usage_service = usage_service

    async def update_usage(self, data):
        return await self.usage_service.update_usage(data)

    async def get_usage(self, sim_id):
        return await self.usage_service.get_usage(sim_id)
