import asyncio

from aiogram import Bot, Dispatcher

from app.config.settings import settings
from app.handlers.user.start import router


async def main():
    bot = Bot(settings.bot_token)

    dp = Dispatcher()

    dp.include_router(router)

    print("✅ NEX ishga tushdi...")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())