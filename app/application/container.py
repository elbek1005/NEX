from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.ext.asyncio import AsyncEngine

from app.services.user import UserService


@dataclass(frozen=True, slots=True)
class Container:
    """Runtime dependencies assembled at the application's edge."""

    engine: AsyncEngine
    user_service: UserService

    async def dispose(self) -> None:
        await self.engine.dispose()
