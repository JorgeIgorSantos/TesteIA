from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class Sale(Base):
    __tablename__ = "sales"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    total_value = Column(Float, default=0.0)
    discount = Column(Float, default=0.0)
    net_profit = Column(Float, default=0.0) # Lucro estimado calculado na venda
    
    status = Column(String, default="completed") # completed, cancelled
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User")
    items = relationship("SaleItem", back_populates="sale")

class SaleItem(Base):
    __tablename__ = "sale_items"
    id = Column(Integer, primary_key=True, index=True)
    sale_id = Column(Integer, ForeignKey("sales.id"))
    part_id = Column(Integer, ForeignKey("parts.id"))
    
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    cost_price_at_time = Column(Float, nullable=False) # Guardar o custo da peça no momento da venda para cálculo real de lucro
    
    sale = relationship("Sale", back_populates="items")
    part = relationship("Part")
