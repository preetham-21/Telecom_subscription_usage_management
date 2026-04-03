from pydantic import BaseModel, Field


class PlanCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: int = Field(ge=0)
    validity_days: int = Field(gt=0)
    data_limit: str
    calls: str
    description: str = ""
    category: str = "Popular"
    speed: str = ""
    sms_benefits: str = ""
    popular: bool = False
