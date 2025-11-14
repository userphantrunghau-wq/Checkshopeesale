from pydantic import BaseModel
from typing import Optional

class ProductBase(BaseModel):
    id: int
    name: str
    image_url: Optional[str] = None
    url: Optional[str] = None
    class Config:
        orm_mode = True

class VariantBase(BaseModel):
    id: int
    name: str
    original_price: float
    flash_price: float
    discount_percent: float
    stock: int
    flash_end_time: int
    url: Optional[str] = None
    class Config:
        orm_mode = True

class VariantListItem(BaseModel):
    product: ProductBase
    variant: VariantBase
    class Config:
        orm_mode = True
