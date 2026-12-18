from datetime import datetime

from pydantic import BaseModel, Field


class PricingItemBase(BaseModel):
    section: str = Field(min_length=1, max_length=100)
    subsection: str | None = Field(default=None, max_length=100)
    name: str = Field(min_length=1, max_length=200)
    price: int | None = Field(default=None, ge=0)
    note: str | None = None
    sort_order: int = 0
    is_active: bool = True


class PricingItemCreate(PricingItemBase):
    pass


class PricingItemUpdate(BaseModel):
    section: str | None = Field(default=None, min_length=1, max_length=100)
    subsection: str | None = Field(default=None, max_length=100)
    name: str | None = Field(default=None, min_length=1, max_length=200)
    price: int | None = Field(default=None, ge=0)
    note: str | None = None
    sort_order: int | None = None
    is_active: bool | None = None


class PricingItemOut(PricingItemBase):
    id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None

    class Config:
        from_attributes = True


class PricingAdjust(BaseModel):
    percent: float = Field(ge=-100, le=1000, description="Porcentaje a aplicar (ej. 10 o -5)")
    round_to: int = Field(default=1000, ge=1, le=100000, description="Redondeo final en pesos")


class PricingAdjustOut(BaseModel):
    updated: int
    percent: float
    round_to: int
