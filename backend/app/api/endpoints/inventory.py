from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api import deps
from app.models.part import Part
from app.models.inventory import StockMovement, MovementType
from app.models.audit import AuditLog
from app.schemas.inventory import StockMovement as StockSchema, StockMovementCreate

router = APIRouter()

@router.get("/", response_model=List[StockSchema])
async def read_movements(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Retrieve movements."""
    result = await db.execute(select(StockMovement).order_by(StockMovement.created_at.desc()).offset(skip).limit(limit))
    return result.scalars().all()

@router.post("/", response_model=StockSchema)
async def create_movement(
    *,
    db: AsyncSession = Depends(deps.get_db),
    movement_in: StockMovementCreate,
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Create new movement and update stock."""
    # 1. Get Part
    result = await db.execute(select(Part).filter(Part.id == movement_in.part_id))
    part = result.scalars().first()
    if not part:
        raise HTTPException(status_code=404, detail="Part not found")
    
    # 2. Determine if it's an addition or subtraction
    addition_types = [
        MovementType.PURCHASE, 
        MovementType.RETURN, 
        MovementType.POS_ADJUST, 
        MovementType.TRANSFER_IN
    ]
    
    qty_change = movement_in.quantity
    is_addition = movement_in.type in addition_types
    
    old_quantity = part.quantity
    
    if not is_addition:
        if part.quantity < qty_change:
            raise HTTPException(status_code=400, detail="Insufficient stock")
        new_quantity = part.quantity - qty_change
    else:
        # Update Average Cost if it's a PURCHASE
        if movement_in.type == MovementType.PURCHASE and movement_in.unit_cost > 0:
            total_cost_before = part.quantity * part.average_cost
            total_cost_new = qty_change * movement_in.unit_cost
            part.average_cost = (total_cost_before + total_cost_new) / (part.quantity + qty_change)
            
        new_quantity = part.quantity + qty_change
    
    # 3. Save Movement
    db_obj = StockMovement(
        **movement_in.model_dump(),
        user_id=current_user.id
    )
    db.add(db_obj)
    
    # 4. Update Part Quantity
    part.quantity = new_quantity
    db.add(part)

    # 5. Audit Log
    audit_log = AuditLog(
        user_id=current_user.id,
        table_name="stock_movements",
        record_id=None,
        action="CREATE",
        new_data={
            "part_id": part.id,
            "type": movement_in.type,
            "quantity": movement_in.quantity,
            "old_stock": old_quantity,
            "new_stock": new_quantity
        }
    )
    db.add(audit_log)
    
    await db.commit()
    await db.refresh(db_obj)
    
    audit_log.record_id = db_obj.id
    await db.commit()
    
    return db_obj
