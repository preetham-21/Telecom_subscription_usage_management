from app.exceptions.custom_exceptions import NotFoundException


class UserService:
    def __init__(self, user_repo):
        self.user_repo = user_repo

    async def get_users(self):
        return await self.user_repo.get_all()

    async def delete_user(self, user_id: str):
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundException("User not found")
        await self.user_repo.delete(user_id)
        return {"message": "User deleted"}
