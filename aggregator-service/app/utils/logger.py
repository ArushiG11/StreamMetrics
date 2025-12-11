# app/utils/logger.py
import logging
from ..config import settings


def get_logger(name: str | None = None) -> logging.Logger:
    logger_name = name or settings.service_name
    logger = logging.getLogger(logger_name)

    if logger.handlers:
        # Logger already configured
        return logger

    logger.setLevel(settings.log_level.upper())

    handler = logging.StreamHandler()
    fmt = "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
    handler.setFormatter(logging.Formatter(fmt))

    logger.addHandler(handler)
    logger.propagate = False
    return logger


logger = get_logger()
