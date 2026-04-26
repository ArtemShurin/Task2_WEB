from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional

class ReviewBase(BaseModel):
    name: str
    description: str
    user_name: str
    product_id: UUID
    rate: int

class ReviewCreate(ReviewBase):
    pass

class ReviewUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    rate: Optional[int] = None

class ReviewResponse(ReviewBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True