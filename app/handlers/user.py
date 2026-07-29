from __future__ import annotations

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.services.user import TelegramUserData, UserService

router = Router(name=__name__)


@router.message(CommandStart())
async def start_command(message: Message, user_service: UserService) -> None:
    """Register the sender and render a transport-only response."""
    if message.from_user is None:
        return

    await user_service.register_or_update(
        TelegramUserData(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            language_code=message.from_user.language_code,
            is_bot=message.from_user.is_bot,
        )
    )
    await message.answer(
        "👋 Assalomu alaykum!\n\n"
        "NEX VK Music botiga xush kelibsiz.\n\n"
        "🚀 Bot hozir ishlab chiqilmoqda."
    )
