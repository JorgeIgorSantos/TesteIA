from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.models.inventory import MovementType

class StockMovementBase(BaseModel):
    part_id: int
    type: MovementType
    quantity: int
    unit_cost: float = 0.0
    total_value: float = 0.0
    supplier_id: Optional[int] = None
    sale_id: Optional[int] = None
    observation: Optional[str] = None

class StockMovementCreate(StockMovementBase):
    pass

class StockMovement(StockMovementBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
