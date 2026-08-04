"""
Centralized logging configuration for the Market Intelligence System.
"""

from pathlib import Path

from loguru import logger

from src.config.constants import LOG_DIR


def setup_logger() -> None:
    """
    Configure application logging.
    """

    # Create logs directory if it doesn't exist
    Path(LOG_DIR).mkdir(parents=True, exist_ok=True)

    # Remove default logger
    logger.remove()

    # Console logging
    logger.add(
        sink=lambda msg: print(msg, end=""),
        level="INFO",
        colorize=True,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
               "<level>{level: <8}</level> | "
               "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
               "<level>{message}</level>",
    )

    # File logging
    logger.add(
        LOG_DIR / "app.log",
        rotation="10 MB",
        retention="7 days",
        compression="zip",
        level="DEBUG",
        enqueue=True,
        backtrace=True,
        diagnose=True,
    )


def get_logger():
    """
    Return configured logger instance.
    """
    return logger