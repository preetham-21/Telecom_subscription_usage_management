from pydantic import BaseModel


class RechargeCreate(BaseModel):
    sim_id: str
    plan_id: str


class RechargeRequestCreate(BaseModel):
    sim_id: str
    plan_id: str
    customer_note: str = ""


class RechargeRequestDecision(BaseModel):
    admin_note: str = ""
