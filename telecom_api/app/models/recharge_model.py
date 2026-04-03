from pydantic import BaseModel
from datetime import datetime

class Recharge(BaseModel):
    sim_id: str
    plan_id: str
    amount: int
    status: str
    recharged_at: datetime = datetime.utcnow()