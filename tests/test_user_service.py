from __future__ import annotations

from datetime import UTC, datetime

import pytest

from app.domain.users import User
from app.services.user import TelegramUserData, UserService


class FakeUserRepository:
    def __init__(self) -> None:
        self.received: dict[str, object] | None = None

    async def upsert(self, **kwargs: object) -> User:
        self.received = kwargs
        now = datetime.now(UTC)
        return User(
            id=1,
            telegram_id=int(kwargs["telegram_id"]),
            username=kwargs["username"] if isinstance(kwargs["username"], str) else None,
            first_name=str(kwargs["first_name"]),
            language_code=(
                kwargs["language_code"] if isinstance(kwargs["language_code"], str) else None
            ),
            is_bot=bool(kwargs["is_bot"]),
            created_at=now,
            updated_at=now,
        )


@pytest.mark.asyncio
async def test_register_or_update_delegates_to_repository() -> None:
    repository = FakeUserRepository()
    service = UserService(repository)

    user = await service.register_or_update(
        TelegramUserData(
            telegram_id=42,
            username="nex_user",
            first_name="Nex",
            language_code="uz",
            is_bot=False,
        )
    )

    assert user.telegram_id == 42
    assert repository.received == {
        "telegram_id": 42,
        "username": "nex_user",
        "first_name": "Nex",
        "language_code": "uz",
        "is_bot": False,
    }
