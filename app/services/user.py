from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from app.domain.users import User


class UserRepository(Protocol):
    async def upsert(
        self,
        *,
        telegram_id: int,
        username: str | None,
        first_name: str,
        language_code: str | None,
        is_bot: bool,
    ) -> User: ...


@dataclass(frozen=True, slots=True)
class TelegramUserData:
    telegram_id: int
    username: str | None
    first_name: str
    language_code: str | None
    is_bot: bool

class UserService:
    """Application use cases for users; independent of Telegram handlers."""

    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository

    async def register_or_update(self, user_data: TelegramUserData) -> User:
        return await self._user_repository.upsert(
            telegram_id=user_data.telegram_id,
            username=user_data.username,
            first_name=user_data.first_name,
            language_code=user_data.language_code,
            is_bot=user_data.is_bot,
        )
