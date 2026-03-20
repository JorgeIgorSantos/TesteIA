from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.security import get_password_hash
from app.models.user import User, UserRole
from app.models.vehicle import VehicleType

async def init_db(db: AsyncSession) -> None:
    # 1. Create Admin User
    result = await db.execute(select(User).filter(User.email == "admin@autostock.com"))
    user = result.scalars().first()
    if not user:
        user = User(
            email="admin@autostock.com",
            hashed_password=get_password_hash("admin123"),
            full_name="Administrator",
            role=UserRole.ADMIN,
            is_active=True
        )
        db.add(user)
    
    # 2. Create Initial Vehicle Types
    types = ["Carro", "Caminhonete", "Caminhão", "Máquina Pesada", "Máquina Agrícola", "Moto"]
    for t_name in types:
        res = await db.execute(select(VehicleType).filter(VehicleType.name == t_name))
        if not res.scalars().first():
            vt = VehicleType(name=t_name)
            db.add(vt)
            
    await db.commit()
