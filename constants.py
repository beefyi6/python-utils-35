import platform

# Default click interval in seconds
DEFAULT_INTERVAL = 0.1

# Mouse button identifiers
LEFT_BUTTON = 'left'
RIGHT_BUTTON = 'right'
MIDDLE_BUTTON = 'middle'

# Supported operating systems
OS_WINDOWS = 'Windows'
OS_MACOS = 'Darwin'
OS_LINUX = 'Linux'

# Configuration constraints
MIN_INTERVAL = 0.001
MAX_INTERVAL = 60.0

# Screen resolution bounds placeholders
DEFAULT_SCREEN_WIDTH = 1920
DEFAULT_SCREEN_HEIGHT = 1080

# Click event types
SINGLE_CLICK = 'single'
DOUBLE_CLICK = 'double'

# Current platform identifier
CURRENT_OS = platform.system()

# Global key mapping for emergency stop
EMERGENCY_STOP_KEY = 'f9'

# Serialization settings
CONFIG_FILE_PATH = 'autoclicker_config.json'
ENCODING = 'utf-8'

def get_valid_buttons():
    """Return list of supported mouse buttons."""
    return [LEFT_BUTTON, RIGHT_BUTTON, MIDDLE_BUTTON]