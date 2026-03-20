from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime

class SupplierPartPriceBase(BaseModel):
    supplier_id: int
    cost_price: float
    lead_time: Optional[int] = 0
    is_main: Optional[bool] = False

class SupplierPartPriceCreate(SupplierPartPriceBase):
    pass

class SupplierPartPrice(SupplierPartPriceBase):
    id: int
    last_quote_date: datetime
    class Config:
        from_attributes = True

class PartVehicleCompatibilityBase(BaseModel):
    vehicle_model_id: int
    year_start: Optional[int] = None
    year_end: Optional[int] = None
    engine: Optional[str] = None
    version: Optional[str] = None
    observations: Optional[str] = None

class PartVehicleCompatibilityCreate(PartVehicleCompatibilityBase):
    pass

class PartVehicleCompatibility(PartVehicleCompatibilityBase):
    id: int
    class Config:
        from_attributes = True

class PartBase(BaseModel):
    name: str
    description: Optional[str] = None
    sku: str
    manufacturer_code: Optional[str] = None
    oem_code: Optional[str] = None
    category_id: int
    brand_id: int
    manufacturer_id: int
    unit: str = "UN"
    location: Optional[str] = None
    min_qty: int = 0
    max_qty: int = 0
    sale_price: float = 0.0
    profit_margin: float = 0.0
    image_url: Optional[str] = None
    ncm: Optional[str] = None
    weight: Optional[float] = None
    dimensions: Optional[str] = None
    is_active: bool = True

class PartCreate(PartBase):
    pass

class PartUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    sku: Optional[str] = None
    manufacturer_code: Optional[str] = None
    oem_code: Optional[str] = None
    category_id: Optional[int] = None
    brand_id: Optional[int] = None
    manufacturer_id: Optional[int] = None
    unit: Optional[str] = None
    location: Optional[str] = None
    min_qty: Optional[int] = None
    max_qty: Optional[int] = None
    sale_price: Optional[float] = None
    profit_margin: Optional[float] = None
    image_url: Optional[str] = None
    ncm: Optional[str] = None
    weight: Optional[float] = None
    dimensions: Optional[str] = None
    is_active: Optional[bool] = None

class Part(PartBase):
    id: int
    quantity: int
    average_cost: float
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    # Optional nested data
    compatibilities: List[PartVehicleCompatibility] = []
    supplier_prices: List[SupplierPartPrice] = []

    class Config:
        from_attributes = True
