from loguru import logger

logger.add(
    "logs/nex.log",
    rotation="10 MB",
    retention="7 days",
    compression="zip",
    level="INFO",
)

log = logger