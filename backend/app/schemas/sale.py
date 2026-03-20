from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class SaleItemBase(BaseModel):
    part_id: int
    quantity: int
    unit_price: float

class SaleItemCreate(SaleItemBase):
    pass

class SaleItem(SaleItemBase):
    id: int
    cost_price_at_time: float
    class Config:
        from_attributes = True

class SaleBase(BaseModel):
    discount: float = 0.0
    status: str = "completed"

class SaleCreate(SaleBase):
    items: List[SaleItemCreate]

class Sale(SaleBase):
    id: int
    user_id: int
    total_value: float
    net_profit: float
    created_at: datetime
    items: List[SaleItem]
    
    class Config:
        from_attributes = True
