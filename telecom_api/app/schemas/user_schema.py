from pydantic import BaseModel


class UserResponse(BaseModel):
    _id: str
    name: str
    email: str
    role: str
    is_active: bool
