from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class Part(Base):
    __tablename__ = "parts"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    description = Column(String)
    sku = Column(String, unique=True, index=True) # Código Interno
    manufacturer_code = Column(String, index=True)
    oem_code = Column(String, index=True) # Código Original
    
    category_id = Column(Integer, ForeignKey("categories.id"))
    brand_id = Column(Integer, ForeignKey("brands.id"))
    manufacturer_id = Column(Integer, ForeignKey("manufacturers.id"))
    
    unit = Column(String, default="UN") # Unidade de medida
    location = Column(String) # Localização no estoque
    
    min_qty = Column(Integer, default=0)
    max_qty = Column(Integer, default=0)
    quantity = Column(Integer, default=0) # Cache do estoque atual
    
    average_cost = Column(Float, default=0.0)
    sale_price = Column(Float, default=0.0)
    profit_margin = Column(Float, default=0.0)
    
    image_url = Column(String)
    ncm = Column(String)
    weight = Column(Float)
    dimensions = Column(String) # "LxAxP"
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    category = relationship("Category")
    brand = relationship("Brand")
    manufacturer = relationship("Manufacturer")
    compatibilities = relationship("PartVehicleCompatibility", back_populates="part")
    supplier_prices = relationship("SupplierPartPrice", back_populates="part")

    def calculate_margin(self) -> float:
        if self.sale_price and self.average_cost:
            return ((self.sale_price - self.average_cost) / self.sale_price) * 100
        return 0.0

class PartVehicleCompatibility(Base):
    __tablename__ = "part_vehicle_compatibilities"
    id = Column(Integer, primary_key=True, index=True)
    part_id = Column(Integer, ForeignKey("parts.id"))
    vehicle_model_id = Column(Integer, ForeignKey("vehicle_models.id"))
    year_start = Column(Integer)
    year_end = Column(Integer)
    engine = Column(String) # Ex: 1.0, 2.0 Turbo
    version = Column(String)
    observations = Column(String)

    part = relationship("Part", back_populates="compatibilities")
    vehicle_model = relationship("VehicleModel")

class SupplierPartPrice(Base):
    __tablename__ = "supplier_part_prices"
    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"))
    part_id = Column(Integer, ForeignKey("parts.id"))
    cost_price = Column(Float, nullable=False)
    lead_time = Column(Integer) # Prazo de entrega em dias
    last_quote_date = Column(DateTime(timezone=True), server_default=func.now())
    is_main = Column(Boolean, default=False)
    
    part = relationship("Part", back_populates="supplier_prices")
    supplier = relationship("Supplier")

    __table_args__ = (UniqueConstraint('supplier_id', 'part_id', name='_supplier_part_uc'),)
