import asyncio
import os

from aiogram import Bot, Dispatcher

from core.db.database import init_models
from core.db.sql_queries import init_faq, init_specialists, get_specialists, get_specialist_types
from core.handlers import booking, ask, start, appointments, faq
from core.logger import logger
from core.middleware.auth_middleware import AuthMiddleware
from core.middleware.logging_middleware import LoggingMiddleware

SPECIALISTS = []
SPECIALIST_TYPES = []

async def main():
    logger.info(f"port {os.getenv('POSTGRES_PORT')}")
    await init_models()
    await init_faq()
    await init_specialists()

    global SPECIALISTS
    SPECIALISTS = await get_specialists()
    global SPECIALIST_TYPES
    SPECIALIST_TYPES = await get_specialist_types()
    logger.info(f"SPECIALIST_TYPES: {SPECIALIST_TYPES}")
    for s in SPECIALIST_TYPES:
        logger.info(s.name)
    bot = Bot(token=os.getenv('BOT_TOKEN'))
    dp = Dispatcher()

    dp.message.middleware(LoggingMiddleware())
    dp.callback_query.middleware(LoggingMiddleware())
    dp.message.middleware(AuthMiddleware())

    dp.include_router(start.router)
    dp.include_router(booking.router)
    dp.include_router(appointments.router)
    dp.include_router(ask.ask_router)
    dp.include_router(faq.router)

    logger.info("Бот запускается...")

    logger.info("Бот запустился...")

    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())