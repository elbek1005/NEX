from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 Assalomu alaykum!\n\n"
        "NEX VK Music botiga xush kelibsiz.\n\n"
        "🚀 Bot hozir ishlab chiqilmoqda."
    )