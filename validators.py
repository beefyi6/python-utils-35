from typing import Union, Tuple

def validate_coordinates(x: int, y: int) -> bool:
    """Verify that screen coordinates are non-negative integers."""
    return isinstance(x, int) and isinstance(y, int) and x >= 0 and y >= 0

def validate_interval(interval: Union[int, float]) -> bool:
    """Check if the click interval is a positive numerical value."""
    return isinstance(interval, (int, float)) and interval > 0

def validate_button(button: str) -> bool:
    """Validate that the mouse button input is supported."""
    supported = ('left', 'right', 'middle')
    return isinstance(button, str) and button.lower() in supported

def sanitize_config(x: int, y: int, interval: float, button: str) -> Tuple[int, int, float, str]:
    """Validate and return sanitized configuration parameters."""
    if not validate_coordinates(x, y):
        raise ValueError(f"Invalid coordinates: ({x}, {y})")
    if not validate_interval(interval):
        raise ValueError(f"Invalid interval: {interval}")
    if not validate_button(button):
        raise ValueError(f"Invalid mouse button: {button}")
    
    return x, y, float(interval), button.lower()