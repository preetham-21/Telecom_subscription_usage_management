from app.utils.helpers import ensure_document_id, serialize_mongo


class PlanRepository:
    def __init__(self, db):
        self.collection = db["plans"]

    async def create(self, plan: dict):
        plan = ensure_document_id(plan)
        result = await self.collection.insert_one(plan)
        created = await self.collection.find_one({"_id": result.inserted_id})
        return serialize_mongo(created)

    async def get_all(self):
        plans = await self.collection.find().to_list(100)
        return serialize_mongo(plans)

    async def update(self, plan_id: str, data: dict):
        await self.collection.update_one({"_id": plan_id}, {"$set": data})
        updated = await self.collection.find_one({"_id": plan_id})
        return serialize_mongo(updated)

    async def delete(self, plan_id: str):
        return await self.collection.delete_one({"_id": plan_id})

    async def get_by_id(self, plan_id: str):
        plan = await self.collection.find_one({"_id": plan_id})
        return serialize_mongo(plan)
