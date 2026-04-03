from __future__ import annotations

from copy import deepcopy
from uuid import uuid4

from fastapi import Request

from app.core.config import settings
from app.core.sample_data import seed_sample_data
from app.db.mongo_client import mongo_client


class InMemoryInsertResult:
    def __init__(self, inserted_id: str):
        self.inserted_id = inserted_id


class InMemoryUpdateResult:
    def __init__(self, matched_count: int):
        self.matched_count = matched_count


class InMemoryDeleteResult:
    def __init__(self, deleted_count: int):
        self.deleted_count = deleted_count


class InMemoryCursor:
    def __init__(self, items: list[dict]):
        self.items = items

    async def to_list(self, _: int | None = None) -> list[dict]:
        return deepcopy(self.items)


class InMemoryCollection:
    def __init__(self):
        self.items: list[dict] = []

    @staticmethod
    def _matches(item: dict, query: dict) -> bool:
        return all(item.get(key) == value for key, value in query.items())

    async def insert_one(self, data: dict) -> InMemoryInsertResult:
        item = deepcopy(data)
        item.setdefault("_id", uuid4().hex)
        self.items.append(item)
        return InMemoryInsertResult(item["_id"])

    async def find_one(self, query: dict) -> dict | None:
        for item in self.items:
            if self._matches(item, query):
                return deepcopy(item)
        return None

    def find(self, query: dict | None = None) -> InMemoryCursor:
        query = query or {}
        results = [item for item in self.items if self._matches(item, query)]
        return InMemoryCursor(results)

    async def update_one(self, query: dict, update: dict) -> InMemoryUpdateResult:
        matched = 0
        updates = update.get("$set", {})
        for item in self.items:
            if self._matches(item, query):
                item.update(deepcopy(updates))
                matched = 1
                break
        return InMemoryUpdateResult(matched)

    async def delete_one(self, query: dict) -> InMemoryDeleteResult:
        for index, item in enumerate(self.items):
            if self._matches(item, query):
                self.items.pop(index)
                return InMemoryDeleteResult(1)
        return InMemoryDeleteResult(0)


class InMemoryDatabase:
    def __init__(self):
        self._collections: dict[str, InMemoryCollection] = {}

    def __getitem__(self, name: str) -> InMemoryCollection:
        if name not in self._collections:
            self._collections[name] = InMemoryCollection()
        return self._collections[name]


async def connect_to_database(app) -> None:
    if settings.USE_IN_MEMORY_DB:
        app.state.db = InMemoryDatabase()
        return

    app.state.db = mongo_client.get_db()
    await seed_sample_data(app.state.db)


async def disconnect_from_database(app) -> None:
    if not settings.USE_IN_MEMORY_DB:
        mongo_client.close()
    app.state.db = None


async def get_database(request: Request) -> InMemoryDatabase:
    return request.app.state.db
