class UserController:
    def __init__(self, user_service):
        self.user_service = user_service

    async def get_users(self):
        return await self.user_service.get_users()

    async def delete_user(self, user_id):
        return await self.user_service.delete_user(user_id)
