from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.api import deps
from app.models.part import Part
from app.models.sale import Sale, SaleItem
from app.models.inventory import StockMovement, MovementType
from app.models.audit import AuditLog
from app.schemas.sale import Sale as SaleSchema, SaleCreate
import json

router = APIRouter()

@router.get("/", response_model=List[SaleSchema])
async def read_sales(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Retrieve sales."""
    result = await db.execute(
        select(Sale).options(selectinload(Sale.items)).offset(skip).limit(limit)
    )
    return result.scalars().all()

@router.post("/", response_model=SaleSchema)
async def create_sale(
    *,
    db: AsyncSession = Depends(deps.get_db),
    sale_in: SaleCreate,
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Create new sale and update stock."""
    # 1. Create Sale object
    db_sale = Sale(
        user_id=current_user.id,
        discount=sale_in.discount,
        status=sale_in.status
    )
    db.add(db_sale)
    
    total_value = 0.0
    total_cost = 0.0
    
    # 2. Process items
    for item_in in sale_in.items:
        result = await db.execute(select(Part).filter(Part.id == item_in.part_id))
        part = result.scalars().first()
        if not part:
            raise HTTPException(status_code=404, detail=f"Part {item_in.part_id} not found")
        
        if part.quantity < item_in.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for part {part.name}")
        
        # Calculate totals
        item_total = item_in.quantity * item_in.unit_price
        item_cost = item_in.quantity * part.average_cost
        
        total_value += item_total
        total_cost += item_cost
        
        # Create Sale Item
        db_item = SaleItem(
            part_id=item_in.part_id,
            quantity=item_in.quantity,
            unit_price=item_in.unit_price,
            cost_price_at_time=part.average_cost
        )
        db_sale.items.append(db_item)
        
        # Update Stock
        part.quantity -= item_in.quantity
        db.add(part)
        
        # Record Stock Movement
        movement = StockMovement(
            part_id=part.id,
            user_id=current_user.id,
            type=MovementType.SALE,
            quantity=item_in.quantity,
            unit_cost=part.average_cost,
            total_value=item_total,
            observation=f"Venda registrada por {current_user.full_name}"
        )
        db.add(movement)

    db_sale.total_value = total_value - sale_in.discount
    db_sale.net_profit = (total_value - sale_in.discount) - total_cost
    
    # Register Audit Log
    audit_log = AuditLog(
        user_id=current_user.id,
        table_name="sales",
        record_id=None, # Will be set after flush
        action="CREATE",
        new_data={
            "total_value": db_sale.total_value,
            "discount": db_sale.discount,
            "items_count": len(db_sale.items)
        }
    )
    db.add(audit_log)

    await db.commit()
    await db.refresh(db_sale)
    
    # Update audit log with sale id
    audit_log.record_id = db_sale.id
    await db.commit()
    
    return db_sale
