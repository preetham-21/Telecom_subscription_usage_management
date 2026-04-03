class AdminController:
    def __init__(self, service):
        self.service = service

    async def get_users(self):
        return await self.service.get_users()

    async def delete_user(self, user_id):
        return await self.service.delete_user(user_id)

    async def get_overview(self):
        return await self.service.get_overview()
