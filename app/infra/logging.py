from __future__ import annotations

import sys

from loguru import logger

from app.config.settings import Settings


def configure_logging(settings: Settings) -> None:
    """Configure structured stdout and rotating application logs once at startup."""
    logger.remove()
    logger.add(sys.stderr, level=settings.log_level, serialize=settings.environment == "production")
    logger.add(
        settings.log_path,
        level=settings.log_level,
        rotation="10 MB",
        retention="7 days",
        compression="zip",
        enqueue=True,
    )
