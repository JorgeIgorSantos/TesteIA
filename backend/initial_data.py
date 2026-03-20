import asyncio
import logging
from app.db.session import async_session
from app.db.init_db import init_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main() -> None:
    logger.info("Creating initial data")
    async with async_session() as session:
        await init_db(session)
    logger.info("Initial data created")

if __name__ == "__main__":
    asyncio.run(main())
