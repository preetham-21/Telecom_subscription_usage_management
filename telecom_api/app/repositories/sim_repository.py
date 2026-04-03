from app.utils.helpers import ensure_document_id, serialize_mongo


class SIMRepository:
    def __init__(self, db):
        self.collection = db["sims"]

    async def create(self, sim: dict):
        sim = ensure_document_id(sim)
        result = await self.collection.insert_one(sim)
        created = await self.collection.find_one({"_id": result.inserted_id})
        return serialize_mongo(created)

    async def get_by_user(self, user_id: str):
        sims = await self.collection.find({"user_id": user_id}).to_list(100)
        return serialize_mongo(sims)

    async def get_all(self):
        sims = await self.collection.find().to_list(200)
        return serialize_mongo(sims)

    async def update_status(self, sim_id: str, status: str):
        await self.collection.update_one({"_id": sim_id}, {"$set": {"status": status}})
        updated = await self.collection.find_one({"_id": sim_id})
        return serialize_mongo(updated)

    async def get_by_id(self, sim_id: str):
        sim = await self.collection.find_one({"_id": sim_id})
        return serialize_mongo(sim)
