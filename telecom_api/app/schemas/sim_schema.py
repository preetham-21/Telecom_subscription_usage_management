from pydantic import BaseModel


class SIMCreate(BaseModel):
    mobile_number: str
    user_id: str
