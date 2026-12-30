import logging
import sys
from typing import Optional

class ClickerLogger:
    _instance: Optional['ClickerLogger'] = None

    def __init__(self, name: str = 'autoclicker') -> None:
        self.logger = logging.getLogger(name)
        if not self.logger.handlers:
            self.logger.setLevel(logging.INFO)
            handler = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    @classmethod
    def get_logger(cls, name: str = 'autoclicker') -> logging.Logger:
        if cls._instance is None:
            cls._instance = cls(name)
        return cls._instance.logger

def setup_logging(debug_mode: bool = False) -> logging.Logger:
    logger = ClickerLogger.get_logger()
    if debug_mode:
        logger.setLevel(logging.DEBUG)
    return logger
