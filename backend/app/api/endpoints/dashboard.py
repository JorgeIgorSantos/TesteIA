from typing import Any, Dict
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.api import deps
from app.models.part import Part
from app.models.inventory import StockMovement
from app.models.sale import Sale

router = APIRouter()

@router.get("/", response_model=Dict[str, Any])
async def get_dashboard_stats(
    db: AsyncSession = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Get main dashboard statistics."""
    # Total parts
    total_parts_res = await db.execute(select(func.count(Part.id)))
    total_parts = total_parts_res.scalar()
    
    # Total stock value (quantity * average_cost)
    total_stock_value_res = await db.execute(select(func.sum(Part.quantity * Part.average_cost)))
    total_stock_value = total_stock_value_res.scalar() or 0.0
    
    # Low stock count
    low_stock_res = await db.execute(select(func.count(Part.id)).filter(Part.quantity <= Part.min_qty))
    low_stock_count = low_stock_res.scalar()
    
    # Total sales (count and sum)
    total_sales_res = await db.execute(select(func.count(Sale.id), func.sum(Sale.total_value)))
    total_sales_count, total_sales_sum = total_sales_res.first()
    
    # Total profit
    total_profit_res = await db.execute(select(func.sum(Sale.net_profit)))
    total_profit = total_profit_res.scalar() or 0.0
    
    return {
        "total_parts": total_parts,
        "total_stock_value": round(total_stock_value, 2),
        "low_stock_count": low_stock_count,
        "total_sales_count": total_sales_count,
        "total_sales_value": round(total_sales_sum or 0.0, 2),
        "total_profit": round(total_profit, 2)
    }
