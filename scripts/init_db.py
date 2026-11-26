import asyncio
import logging
import sys
from src.db.base import Base
from src.db.models import (
    Attempt,
    LearningContent,
    LearningSession,
    User,
    UserProfile,
    UserVocabulary,
    VocabItem,
)
from src.db.session import engine

logging.basicConfig(level=logging.INFO, stream=sys.stdout)
logger = logging.getLogger("init_db")


async def init_models() -> None:
    logger.info("PostgreSQL jadvallari yaratilmoqda...")
    async with engine.begin() as conn:
        # Kerakli jadvallarni yaratish
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Barcha jadvallar muvaffaqiyatli yaratildi!")


if __name__ == "__main__":
    asyncio.run(init_models())
