from pydantic import BaseModel, Field


class UsageCreate(BaseModel):
    sim_id: str
    data_used: int = Field(ge=0)
    call_minutes: int = Field(ge=0)
    sms_count: int = Field(ge=0)
