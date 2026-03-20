from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api import deps
from app.models.support import Category, Brand, Manufacturer
from app.models.vehicle import VehicleType, VehicleBrand, VehicleModel
from app.schemas import support as support_schemas
from app.schemas import vehicle as vehicle_schemas

router = APIRouter()

# Categories
@router.get("/categories", response_model=List[support_schemas.Category])
async def read_categories(db: AsyncSession = Depends(deps.get_db)) -> Any:
    result = await db.execute(select(Category))
    return result.scalars().all()

@router.post("/categories", response_model=support_schemas.Category)
async def create_category(cat: support_schemas.CategoryCreate, db: AsyncSession = Depends(deps.get_db)) -> Any:
    db_obj = Category(**cat.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

# Brands
@router.get("/brands", response_model=List[support_schemas.Brand])
async def read_brands(db: AsyncSession = Depends(deps.get_db)) -> Any:
    result = await db.execute(select(Brand))
    return result.scalars().all()

@router.post("/brands", response_model=support_schemas.Brand)
async def create_brand(brand: support_schemas.BrandCreate, db: AsyncSession = Depends(deps.get_db)) -> Any:
    db_obj = Brand(**brand.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

# Vehicle Types
@router.get("/vehicle-types", response_model=List[vehicle_schemas.VehicleType])
async def read_vehicle_types(db: AsyncSession = Depends(deps.get_db)) -> Any:
    result = await db.execute(select(VehicleType))
    return result.scalars().all()

@router.post("/vehicle-types", response_model=vehicle_schemas.VehicleType)
async def create_vehicle_type(vt: vehicle_schemas.VehicleTypeCreate, db: AsyncSession = Depends(deps.get_db)) -> Any:
    db_obj = VehicleType(**vt.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

# Vehicle Models
@router.get("/vehicle-models", response_model=List[vehicle_schemas.VehicleModel])
async def read_vehicle_models(db: AsyncSession = Depends(deps.get_db)) -> Any:
    result = await db.execute(select(VehicleModel))
    return result.scalars().all()
