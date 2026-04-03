from app.utils.helpers import ensure_document_id, serialize_mongo


class UsageRepository:
    def __init__(self, db):
        self.collection = db["usage"]

    async def create(self, usage: dict):
        usage = ensure_document_id(usage)
        result = await self.collection.insert_one(usage)
        created = await self.collection.find_one({"_id": result.inserted_id})
        return serialize_mongo(created)

    async def get_by_sim(self, sim_id: str):
        usage = await self.collection.find({"sim_id": sim_id}).to_list(100)
        return serialize_mongo(usage)

    async def get_all(self):
        usage = await self.collection.find().to_list(200)
        return serialize_mongo(usage)
