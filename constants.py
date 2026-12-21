"""Constants and configuration values for the autoclicker."""

from typing import Final

DEFAULT_DELAY: Final[float] = 0.1
MIN_DELAY: Final[float] = 0.001
MAX_DELAY: Final[float] = 60.0

DEFAULT_BUTTON: Final[str] = "left"
VALID_BUTTONS: Final[tuple[str, ...]] = ("left", "right", "middle")

DEFAULT_ITERATIONS: Final[int] = 0

CONFIG_FILE_NAME: Final[str] = "autoclicker_config.json"
LOG_FILE_NAME: Final[str] = "autoclicker.log"

DEFAULT_HOTKEY: Final[str] = "f6"
