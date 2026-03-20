from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@db:5432/auto_stock"
    JWT_SECRET: str = "your_secret_key_here"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    
    PROJECT_NAME: str = "Auto Stock Manager"
    VERSION: str = "1.0.0"

    class Config:
        env_file = ".env"

settings = Settings()
