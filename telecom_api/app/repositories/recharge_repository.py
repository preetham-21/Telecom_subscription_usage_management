from app.utils.helpers import ensure_document_id, serialize_mongo


class RechargeRepository:
    def __init__(self, db):
        self.collection = db["recharges"]
        self.request_collection = db["recharge_requests"]

    async def create(self, recharge: dict):
        recharge = ensure_document_id(recharge)
        result = await self.collection.insert_one(recharge)
        created = await self.collection.find_one({"_id": result.inserted_id})
        return serialize_mongo(created)

    async def get_history(self, sim_id: str):
        recharges = await self.collection.find({"sim_id": sim_id}).to_list(100)
        return serialize_mongo(recharges)

    async def get_all_history(self):
        recharges = await self.collection.find().to_list(200)
        return serialize_mongo(recharges)

    async def create_request(self, recharge_request: dict):
        recharge_request = ensure_document_id(recharge_request)
        result = await self.request_collection.insert_one(recharge_request)
        created = await self.request_collection.find_one({"_id": result.inserted_id})
        return serialize_mongo(created)

    async def get_request_by_id(self, request_id: str):
        request = await self.request_collection.find_one({"_id": request_id})
        return serialize_mongo(request)

    async def get_requests(self):
        requests = await self.request_collection.find().to_list(200)
        return serialize_mongo(requests)

    async def get_requests_by_user(self, user_id: str):
        requests = await self.request_collection.find({"user_id": user_id}).to_list(200)
        return serialize_mongo(requests)

    async def update_request(self, request_id: str, data: dict):
        await self.request_collection.update_one({"_id": request_id}, {"$set": data})
        updated = await self.request_collection.find_one({"_id": request_id})
        return serialize_mongo(updated)
