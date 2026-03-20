from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class VehicleType(Base):
    __tablename__ = "vehicle_types"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True) # Ex: Carro, Moto, Caminhão

class VehicleBrand(Base):
    __tablename__ = "vehicle_brands"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type_id = Column(Integer, ForeignKey("vehicle_types.id"))
    
    type = relationship("VehicleType")

class VehicleModel(Base):
    __tablename__ = "vehicle_models"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    brand_id = Column(Integer, ForeignKey("vehicle_brands.id"))
    
    brand = relationship("VehicleBrand")
