class SIMController:
    def __init__(self, sim_service):
        self.sim_service = sim_service

    async def activate_sim(self, data, agent_id):
        return await self.sim_service.activate_sim(data, agent_id)

    async def get_my_sims(self, user_id):
        return await self.sim_service.get_user_sims(user_id)

    async def suspend_sim(self, sim_id):
        return await self.sim_service.suspend_sim(sim_id)
