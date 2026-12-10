import platform

# Operating system identification
IS_WINDOWS = platform.system() == "Windows"
IS_MACOS = platform.system() == "Darwin"
IS_LINUX = platform.system() == "Linux"

# Mouse button identifiers
LEFT_BUTTON = "left"
RIGHT_BUTTON = "right"
MIDDLE_BUTTON = "middle"

# Timing constraints
MIN_INTERVAL = 0.001
MAX_INTERVAL = 60.0
DEFAULT_INTERVAL = 0.1

# Configuration keys for storage
CONFIG_FILE = "config.json"
KEY_CLICK_INTERVAL = "click_interval"
KEY_CLICK_BUTTON = "click_button"
KEY_TOGGLE_HOTKEY = "toggle_hotkey"

# Error messages
ERR_INVALID_INTERVAL = "Interval must be between 0.001 and 60.0 seconds."
ERR_INVALID_BUTTON = "Button must be left, right, or middle."

# Default settings
DEFAULT_HOTKEY = "f6"
DEFAULT_CONFIG = {
    KEY_CLICK_INTERVAL: DEFAULT_INTERVAL,
    KEY_CLICK_BUTTON: LEFT_BUTTON,
    KEY_TOGGLE_HOTKEY: DEFAULT_HOTKEY
}