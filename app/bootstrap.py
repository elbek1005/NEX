from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.redis import RedisStorage
from loguru import logger

from app.application.container import Container
from app.application.middleware import ServiceMiddleware
from app.config.settings import Settings, get_settings
from app.handlers import routers
from app.infra.database.session import create_session_factory, create_sqlalchemy_engine
from app.infra.logging import configure_logging
from app.repositories.user import SqlAlchemyUserRepository
from app.services.user import UserService


def create_container(settings: Settings) -> Container:
    """Create the composition root for application dependencies."""
    engine = create_sqlalchemy_engine(settings.database_url)
    session_factory = create_session_factory(engine)
    user_repository = SqlAlchemyUserRepository(session_factory)
    return Container(engine=engine, user_service=UserService(user_repository))


def create_dispatcher(container: Container, storage: RedisStorage) -> Dispatcher:
    """Build the dispatcher and register transport concerns."""
    dispatcher = Dispatcher(storage=storage)
    dispatcher.update.middleware(ServiceMiddleware(container))
    dispatcher.include_routers(*routers)
    return dispatcher


async def run() -> None:
    """Start long polling and release external resources on shutdown."""
    settings = get_settings()
    configure_logging(settings)
    container = create_container(settings)
    storage = RedisStorage.from_url(settings.redis_url)
    dispatcher = create_dispatcher(container, storage)
    bot = Bot(
        token=settings.bot_token.get_secret_value(),
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    logger.info(
        "Starting {bot_name} in {environment}",
        bot_name=settings.bot_name,
        environment=settings.environment,
    )
    try:
        await dispatcher.start_polling(bot, allowed_updates=dispatcher.resolve_used_update_types())
    except asyncio.CancelledError:
        logger.info("Polling cancelled")
        raise
    finally:
        await _close_resources(bot.close, storage.close, container.dispose)
        logger.info("Shutdown complete")


async def _close_resources(*closers: Callable[[], Awaitable[None]]) -> None:
    for close in closers:
        try:
            await close()
        except Exception:
            logger.exception("Failed to close application resource")
