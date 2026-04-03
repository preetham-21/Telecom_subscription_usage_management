from copy import deepcopy
from uuid import uuid4


def serialize_mongo(data):
    if data is None:
        return None
    if isinstance(data, list):
        return [serialize_mongo(item) for item in data]

    item = deepcopy(data)
    if "_id" in item:
        item["_id"] = str(item["_id"])
    return item


def model_to_dict(model) -> dict:
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()


def ensure_document_id(data: dict) -> dict:
    item = deepcopy(data)
    item.setdefault("_id", uuid4().hex)
    return item
