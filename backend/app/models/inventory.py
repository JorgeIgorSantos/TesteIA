from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum
from sqlalchemy.sql import func
import enum
from app.db.base_class import Base

class MovementType(str, enum.Enum):
    PURCHASE = "purchase" # Compra
    RETURN = "return" # Devolução
    POS_ADJUST = "pos_adjust" # Ajuste positivo
    TRANSFER_IN = "transfer_in" # Transferência recebida
    
    SALE = "sale" # Venda
    LOSS = "loss" # Perda
    NEG_ADJUST = "neg_adjust" # Ajuste negativo
    INTERNAL_USE = "internal_use" # Uso interno
    TRANSFER_OUT = "transfer_out" # Transferência enviada

class StockMovement(Base):
    __tablename__ = "stock_movements"
    id = Column(Integer, primary_key=True, index=True)
    part_id = Column(Integer, ForeignKey("parts.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    
    type = Column(Enum(MovementType), nullable=False)
    quantity = Column(Integer, nullable=False) # Sempre positivo, o sinal é pelo type
    
    unit_cost = Column(Float, default=0.0)
    total_value = Column(Float, default=0.0)
    
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=True)
    sale_id = Column(Integer, ForeignKey("sales.id"), nullable=True)
    
    observation = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
