import logging
import sys
from typing import Optional

class ClickerLogger:
    def __init__(self, name: str = "python-utils-35", level: int = logging.INFO) -> None:
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        if not self.logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter(
                "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def debug(self, message: str) -> None:
        self.logger.debug(message)

    def info(self, message: str) -> None:
        self.logger.info(message)

    def warning(self, message: str) -> None:
        self.logger.warning(message)

    def error(self, message: str, exc_info: Optional[bool] = None) -> None:
        self.logger.error(message, exc_info=exc_info)

    def critical(self, message: str) -> None:
        self.logger.critical(message)

def get_logger(name: str = "python-utils-35") -> ClickerLogger:
    return ClickerLogger(name)
