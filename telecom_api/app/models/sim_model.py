from pydantic import BaseModel

class SIM(BaseModel):
    mobile_number: str
    user_id: str
    status: str = "inactive"
    activated_by: str | None = None