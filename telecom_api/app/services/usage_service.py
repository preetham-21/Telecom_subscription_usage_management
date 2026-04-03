from datetime import datetime, timezone

from app.exceptions.custom_exceptions import NotFoundException


class UsageService:
    def __init__(self, usage_repo, sim_repo):
        self.usage_repo = usage_repo
        self.sim_repo = sim_repo

    async def update_usage(self, data):
        sim = await self.sim_repo.get_by_id(data.sim_id)
        if not sim:
            raise NotFoundException("SIM not found")

        usage = {
            "sim_id": data.sim_id,
            "data_used": data.data_used,
            "call_minutes": data.call_minutes,
            "sms_count": data.sms_count,
            "recorded_at": datetime.now(timezone.utc).isoformat(),
        }

        created = await self.usage_repo.create(usage)
        return {"message": "Usage updated", "usage": created}

    async def get_usage(self, sim_id: str):
        sim = await self.sim_repo.get_by_id(sim_id)
        if not sim:
            raise NotFoundException("SIM not found")
        return await self.usage_repo.get_by_sim(sim_id)
