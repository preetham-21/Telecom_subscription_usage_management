from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings


class MongoClient:
    def __init__(self):
        self.client = None

    def _get_client(self):
        if self.client is None:
            self.client = AsyncIOMotorClient(settings.MONGO_URI)
        return self.client

    def get_db(self):
        return self._get_client()[settings.DB_NAME]

    def close(self):
        if self.client is not None:
            self.client.close()
            self.client = None

mongo_client = MongoClient()
