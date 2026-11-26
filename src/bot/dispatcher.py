from aiogram import Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from src.bot.handlers import (
    common,
    modules,
    onboarding,
    reading,
    speaking,
    vocabulary,
    writing,
)


def create_dispatcher() -> Dispatcher:
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Routerlarni tartib bilan ulash
    dp.include_router(common.router)
    dp.include_router(onboarding.router)
    dp.include_router(reading.router)
    dp.include_router(writing.router)
    dp.include_router(speaking.router)
    dp.include_router(vocabulary.router)
    dp.include_router(modules.router)

    return dp
