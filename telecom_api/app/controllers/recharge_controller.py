class RechargeController:
    def __init__(self, recharge_service):
        self.recharge_service = recharge_service

    async def recharge(self, data, actor):
        return await self.recharge_service.recharge(data, actor)

    async def request_recharge(self, data, actor):
        return await self.recharge_service.request_recharge(data, actor)

    async def list_requests(self, actor):
        return await self.recharge_service.list_requests(actor)

    async def approve_request(self, request_id, actor, admin_note: str):
        return await self.recharge_service.approve_request(request_id, actor, admin_note)

    async def reject_request(self, request_id, actor, admin_note: str):
        return await self.recharge_service.reject_request(request_id, actor, admin_note)

    async def history(self, sim_id, actor):
        return await self.recharge_service.history(sim_id, actor)
