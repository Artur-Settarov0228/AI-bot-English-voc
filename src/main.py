import asyncio
import logging
import sys
from aiogram import Bot
from src.bot.dispatcher import create_dispatcher
from src.config.settings import settings

logging.basicConfig(
    level=settings.LOG_LEVEL,
    format="%(asctime)s - [%(levelname)s] - %(name)s - %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


async def main() -> None:
    logger.info("Bot ishga tushirilmoqda...")
    bot = Bot(token=settings.BOT_TOKEN)
    dp = create_dispatcher()

    if settings.BOT_DROP_PENDING_UPDATES:
        await bot.delete_webhook(drop_pending_updates=True)

    logger.info("Bot polling rejimida ish boshladi.")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        logger.info("Bot to'xtatildi.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot foydalanuvchi tomonidan to'xtatildi.")
