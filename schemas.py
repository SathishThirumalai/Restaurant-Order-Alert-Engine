from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional


VALID_STATUSES = ["PLACED", "PREPARING", "READY", "DELIVERED", "DELAYED"]

class OrderCreate(BaseModel):
    customer_name: str
    status: str = "PLACED"
    
    @field_validator("status")
    @classmethod
    def validate_status(cls, v):
        if v.upper() not in VALID_STATUSES:
            raise ValueError(f"Status must be one of {VALID_STATUSES}")
        return v.upper()


class OrderUpdate(BaseModel):
    status: str
    
    @field_validator("status")
    @classmethod
    def validate_status(cls, v):
        if v.upper() not in VALID_STATUSES:
            raise ValueError(f"Status must be one of {VALID_STATUSES}")
        return v.upper()


class OrderResponse(BaseModel):
    id: int
    customer_name: str
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
