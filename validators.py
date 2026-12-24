import logging

logger = logging.getLogger(__name__)

def validate_click_params(interval, duration, button):
    """Validates autoclicker parameters before execution."""
    try:
        if not isinstance(interval, (int, float)) or interval < 0.01:
            raise ValueError(f"Invalid interval: {interval}. Must be >= 0.01.")
        
        if not isinstance(duration, (int, float)) or duration < 0:
            raise ValueError(f"Invalid duration: {duration}. Must be >= 0.")
        
        valid_buttons = ['left', 'right', 'middle']
        if button not in valid_buttons:
            raise ValueError(f"Invalid button: {button}. Choose from {valid_buttons}.")
            
        return True
    except ValueError as e:
        logger.error(f"Validation failed: {e}")
        return False

def sanitize_coordinates(x, y):
    """Ensures coordinates are non-negative integers."""
    try:
        clean_x = int(max(0, x))
        clean_y = int(max(0, y))
        return clean_x, clean_y
    except (TypeError, ValueError):
        logger.warning("Coordinate sanitization failed, defaulting to 0,0")
        return 0, 0