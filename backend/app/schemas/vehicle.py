from typing import Optional
from pydantic import BaseModel

class VehicleTypeBase(BaseModel):
    name: str

class VehicleTypeCreate(VehicleTypeBase):
    pass

class VehicleType(VehicleTypeBase):
    id: int
    class Config:
        from_attributes = True

class VehicleBrandBase(BaseModel):
    name: str
    type_id: int

class VehicleBrandCreate(VehicleBrandBase):
    pass

class VehicleBrand(VehicleBrandBase):
    id: int
    class Config:
        from_attributes = True

class VehicleModelBase(BaseModel):
    name: str
    brand_id: int

class VehicleModelCreate(VehicleModelBase):
    pass

class VehicleModel(VehicleModelBase):
    id: int
    class Config:
        from_attributes = True
