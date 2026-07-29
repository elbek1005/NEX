from __future__ import annotations

from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.domain.users import User
from app.infra.database.models import UserModel


class SqlAlchemyUserRepository:
    """Persistence adapter for Telegram users."""

    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self._session_factory = session_factory

    async def get_by_telegram_id(self, telegram_id: int) -> User | None:
        async with self._session_factory() as session:
            statement = select(UserModel).where(UserModel.telegram_id == telegram_id)
            model = await session.scalar(statement)
            return self._to_entity(model) if model is not None else None

    async def upsert(
        self,
        *,
        telegram_id: int,
        username: str | None,
        first_name: str,
        language_code: str | None,
        is_bot: bool,
    ) -> User:
        async with self._session_factory.begin() as session:
            insert_statement = insert(UserModel).values(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
                language_code=language_code,
                is_bot=is_bot,
            )
            statement = insert_statement.on_conflict_do_update(
                constraint="uq_users_telegram_id",
                set_={
                    "username": insert_statement.excluded.username,
                    "first_name": insert_statement.excluded.first_name,
                    "language_code": insert_statement.excluded.language_code,
                    "is_bot": insert_statement.excluded.is_bot,
                    "updated_at": func.now(),
                },
            ).returning(UserModel)
            model = (await session.execute(statement)).scalar_one()
            return self._to_entity(model)

    @staticmethod
    def _to_entity(model: UserModel) -> User:
        created_at = model.created_at
        updated_at = model.updated_at
        if not isinstance(created_at, datetime) or not isinstance(updated_at, datetime):
            raise RuntimeError("Database did not return user timestamps")
        return User(
            id=model.id,
            telegram_id=model.telegram_id,
            username=model.username,
            first_name=model.first_name,
            language_code=model.language_code,
            is_bot=model.is_bot,
            created_at=created_at,
            updated_at=updated_at,
        )
