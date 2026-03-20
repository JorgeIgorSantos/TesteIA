from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.api import deps
from app.models.supplier import Supplier
from app.schemas.supplier import Supplier as SupplierSchema, SupplierCreate, SupplierUpdate

router = APIRouter()

@router.get("/", response_model=List[SupplierSchema])
async def read_suppliers(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    search: str = Query(None),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Retrieve suppliers."""
    query = select(Supplier)
    if search:
        query = query.filter(
            (Supplier.legal_name.ilike(f"%{search}%")) |
            (Supplier.trade_name.ilike(f"%{search}%")) |
            (Supplier.cnpj_cpf.ilike(f"%{search}%"))
        )
    
    result = await db.execute(query.offset(skip).limit(limit))
    return result.scalars().all()

@router.post("/", response_model=SupplierSchema)
async def create_supplier(
    *,
    db: AsyncSession = Depends(deps.get_db),
    supplier_in: SupplierCreate,
    current_user: Any = Depends(deps.check_role(["admin", "manager"]))
) -> Any:
    """Create new supplier."""
    # Check if CNPJ already exists
    if supplier_in.cnpj_cpf:
        result = await db.execute(select(Supplier).filter(Supplier.cnpj_cpf == supplier_in.cnpj_cpf))
        if result.scalars().first():
            raise HTTPException(status_code=400, detail="Supplier with this CNPJ/CPF already exists")
    
    db_obj = Supplier(**supplier_in.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

@router.put("/{id}", response_model=SupplierSchema)
async def update_supplier(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    supplier_in: SupplierUpdate,
    current_user: Any = Depends(deps.check_role(["admin", "manager"]))
) -> Any:
    """Update a supplier."""
    result = await db.execute(select(Supplier).filter(Supplier.id == id))
    db_obj = result.scalars().first()
    if not db_obj:
        raise HTTPException(status_code=404, detail="Supplier not found")
    
    update_data = supplier_in.model_dump(exclude_unset=True)
    for field in update_data:
        setattr(db_obj, field, update_data[field])
    
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

@router.get("/{id}", response_model=SupplierSchema)
async def read_supplier(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    """Get supplier by ID."""
    result = await db.execute(select(Supplier).filter(Supplier.id == id))
    db_obj = result.scalars().first()
    if not db_obj:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return db_obj
