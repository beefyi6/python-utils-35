import logging

def validate_click_coords(x: int, y: int, screen_width: int, screen_height: int) -> bool:
    """Ensures click coordinates fall within valid screen boundaries."""
    try:
        if not (0 <= x <= screen_width and 0 <= y <= screen_height):
            raise ValueError(f"Coordinates ({x}, {y}) outside screen bounds ({screen_width}x{screen_height})")
        return True
    except ValueError as e:
        logging.error(f"Validation failure: {e}")
        return False

def validate_interval(interval: float) -> float:
    """Sanitizes click interval to prevent system resource exhaustion."""
    min_interval = 0.01
    if not isinstance(interval, (int, float)):
        logging.warning("Invalid type for interval, defaulting to 0.1s")
        return 0.1
    return max(min_interval, float(interval))

def validate_button_input(button: str) -> str:
    """Checks if provided mouse button string is supported."""
    supported = ['left', 'right', 'middle']
    if button.lower() not in supported:
        logging.warning(f"Unsupported button '{button}', defaulting to 'left'")
        return 'left'
    return button.lower()