from typing import Optional
from pydantic import BaseModel, EmailStr

class SupplierBase(BaseModel):
    legal_name: str
    trade_name: Optional[str] = None
    cnpj_cpf: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    observations: Optional[str] = None
    is_active: bool = True

class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(BaseModel):
    legal_name: Optional[str] = None
    trade_name: Optional[str] = None
    cnpj_cpf: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    observations: Optional[str] = None
    is_active: Optional[bool] = None

class Supplier(SupplierBase):
    id: int
    class Config:
        from_attributes = True
