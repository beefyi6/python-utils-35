import logging
import sys
from datetime import datetime

def get_logger(name: str) -> logging.Logger:
    """Creates and configures a console-based logger instance."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

def log_event(logger: logging.Logger, message: str, level: str = "info") -> None:
    """Helper for standardized event logging operations."""
    levels = {
        "debug": logger.debug,
        "info": logger.info,
        "warning": logger.warning,
        "error": logger.error
    }
    log_func = levels.get(level.lower(), logger.info)
    log_func(message)

# Default application logger
app_logger = get_logger("python-utils-35")