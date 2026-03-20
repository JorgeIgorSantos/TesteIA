from fastapi import APIRouter

from app.api.endpoints import (
    auth,
    suppliers,
    parts,
    inventory,
    sales,
    dashboard,
    support
)

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
api_router.include_router(parts.router, prefix="/parts", tags=["parts"])
api_router.include_router(inventory.router, prefix="/inventory", tags=["inventory"])
api_router.include_router(sales.router, prefix="/sales", tags=["sales"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
api_router.include_router(support.router, prefix="/support", tags=["support"])
