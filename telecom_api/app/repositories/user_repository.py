from app.utils.helpers import ensure_document_id, serialize_mongo


class UserRepository:
    def __init__(self, db):
        self.collection = db["users"]

    async def get_user_by_email(self, email: str):
        user = await self.collection.find_one({"email": email})
        return serialize_mongo(user)

    async def get_by_id(self, user_id: str):
        user = await self.collection.find_one({"_id": user_id})
        return serialize_mongo(user)

    async def create_user(self, user_data: dict):
        user_data = ensure_document_id(user_data)
        result = await self.collection.insert_one(user_data)
        created = await self.collection.find_one({"_id": result.inserted_id})
        return serialize_mongo(created)

    async def get_all(self):
        users = await self.collection.find().to_list(100)
        return serialize_mongo(users)

    async def delete(self, user_id: str):
        return await self.collection.delete_one({"_id": user_id})

    async def update_password(self, user_id: str, hashed_password: str):
        await self.collection.update_one(
            {"_id": user_id},
            {"$set": {"password": hashed_password}},
        )
