from pydantic import BaseModel

class Plan(BaseModel):
    name: str
    price: int
    validity_days: int
    data_limit: str
    calls: str