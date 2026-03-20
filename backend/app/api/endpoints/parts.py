from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_, and_
from sqlalchemy.orm import selectinload

from app.api import deps
from app.models.part import Part, PartVehicleCompatibility, SupplierPartPrice
from app.schemas.part import (
    Part as PartSchema, 
    PartCreate, 
    PartUpdate,
    PartVehicleCompatibilityCreate,
    SupplierPartPriceCreate
)

router = APIRouter()

@router.get("/", response_model=List[PartSchema])
async def read_parts(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    search: str = Query(None),
    category_id: int = Query(None),
    brand_id: int = Query(None),
    low_stock: bool = Query(None),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Retrieve parts."""
    query = select(Part).options(
        selectinload(Part.compatibilities),
        selectinload(Part.supplier_prices)
    )
    
    filters = []
    if search:
        filters.append(or_(
            Part.name.ilike(f"%{search}%"),
            Part.sku.ilike(f"%{search}%"),
            Part.manufacturer_code.ilike(f"%{search}%"),
            Part.oem_code.ilike(f"%{search}%")
        ))
    
    if category_id:
        filters.append(Part.category_id == category_id)
    if brand_id:
        filters.append(Part.brand_id == brand_id)
    if low_stock:
        filters.append(Part.quantity <= Part.min_qty)
        
    if filters:
        query = query.filter(and_(*filters))
        
    result = await db.execute(query.offset(skip).limit(limit))
    return result.scalars().all()

@router.post("/", response_model=PartSchema)
async def create_part(
    *,
    db: AsyncSession = Depends(deps.get_db),
    part_in: PartCreate,
    current_user: Any = Depends(deps.check_role(["admin", "manager"]))
) -> Any:
    """Create new part."""
    # Check if SKU already exists
    result = await db.execute(select(Part).filter(Part.sku == part_in.sku))
    if result.scalars().first():
        raise HTTPException(status_code=400, detail="Part with this SKU already exists")
    
    db_obj = Part(**part_in.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

@router.get("/{id}", response_model=PartSchema)
async def read_part(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Get part by ID."""
    query = select(Part).filter(Part.id == id).options(
        selectinload(Part.compatibilities),
        selectinload(Part.supplier_prices)
    )
    result = await db.execute(query)
    db_obj = result.scalars().first()
    if not db_obj:
        raise HTTPException(status_code=404, detail="Part not found")
    return db_obj

@router.put("/{id}", response_model=PartSchema)
async def update_part(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    part_in: PartUpdate,
    current_user: Any = Depends(deps.check_role(["admin", "manager"]))
) -> Any:
    """Update a part."""
    result = await db.execute(select(Part).filter(Part.id == id))
    db_obj = result.scalars().first()
    if not db_obj:
        raise HTTPException(status_code=404, detail="Part not found")
    
    update_data = part_in.model_dump(exclude_unset=True)
    for field in update_data:
        setattr(db_obj, field, update_data[field])
    
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

# Compatibility Management
@router.post("/{id}/compatibilities", response_model=PartSchema)
async def add_compatibility(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    comp_in: PartVehicleCompatibilityCreate,
    current_user: Any = Depends(deps.check_role(["admin", "manager"]))
) -> Any:
    """Add vehicle compatibility to a part."""
    comp_db = PartVehicleCompatibility(**comp_in.model_dump(), part_id=id)
    db.add(comp_db)
    await db.commit()
    
    return await read_part(db=db, id=id, current_user=current_user)

# Supplier Prices Management
@router.post("/{id}/supplier-prices", response_model=PartSchema)
async def add_supplier_price(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    price_in: SupplierPartPriceCreate,
    current_user: Any = Depends(deps.check_role(["admin", "manager"]))
) -> Any:
    """Add supplier price to a part."""
    # Check if exists to update or create
    result = await db.execute(
        select(SupplierPartPrice).filter(
            SupplierPartPrice.part_id == id, 
            SupplierPartPrice.supplier_id == price_in.supplier_id
        )
    )
    db_obj = result.scalars().first()
    
    if db_obj:
        for field, value in price_in.model_dump().items():
            setattr(db_obj, field, value)
    else:
        db_obj = SupplierPartPrice(**price_in.model_dump(), part_id=id)
        db.add(db_obj)
    
    await db.commit()
    return await read_part(db=db, id=id, current_user=current_user)
