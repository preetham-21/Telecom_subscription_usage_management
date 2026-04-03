from app.exceptions.custom_exceptions import NotFoundException
from app.utils.validators import validate_mobile


class SIMService:
    def __init__(self, sim_repo, user_repo):
        self.sim_repo = sim_repo
        self.user_repo = user_repo

    async def activate_sim(self, data, agent_id: str):
        validate_mobile(data.mobile_number)
        user = await self.user_repo.get_by_id(data.user_id)
        if not user:
            raise NotFoundException("User not found")

        sim = {
            "mobile_number": data.mobile_number,
            "user_id": data.user_id,
            "status": "active",
            "activated_by": agent_id,
        }
        created_sim = await self.sim_repo.create(sim)
        return {"message": "SIM activated", "sim": created_sim}

    async def get_user_sims(self, user_id: str):
        return await self.sim_repo.get_by_user(user_id)

    async def suspend_sim(self, sim_id: str):
        sim = await self.sim_repo.get_by_id(sim_id)
        if not sim:
            raise NotFoundException("SIM not found")
        updated = await self.sim_repo.update_status(sim_id, "suspended")
        return {"message": "SIM suspended", "sim": updated}
