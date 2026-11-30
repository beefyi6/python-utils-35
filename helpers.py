import logging
import pyautogui
from typing import Tuple, Optional

# Configure logging for autoclicker runtime
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('python-utils-35')

def safe_click(x: int, y: int) -> bool:
    """Performs a click with screen boundary validation."""
    try:
        screen_width, screen_height = pyautogui.size()
        
        if not (0 <= x < screen_width and 0 <= y < screen_height):
            logger.error(f"Coordinates ({x}, {y}) outside screen bounds.")
            return False
            
        pyautogui.click(x, y)
        return True
    except pyautogui.FailSafeException:
        logger.critical("Fail-safe triggered by user. Exiting.")
        return False
    except Exception as e:
        logger.error(f"Unexpected error during click: {e}")
        return False

def get_validated_coords(x: any, y: any) -> Optional[Tuple[int, int]]:
    """Converts and validates user input for screen coordinates."""
    try:
        int_x, int_y = int(x), int(y)
        return (int_x, int_y)
    except (ValueError, TypeError):
        logger.warning(f"Invalid coordinate format: {x}, {y}")
        return None