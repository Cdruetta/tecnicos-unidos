from datetime import datetime
from pydantic import BaseModel, Field


class TagCreate(BaseModel):
    name: str = Field(min_length=1, max_length=80)


class TagOut(BaseModel):
    id: int
    name: str
    slug: str
    created_at: datetime | None = None

    class Config:
        from_attributes = True
