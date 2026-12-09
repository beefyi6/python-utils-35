import re
from typing import Dict, Any, Union

def validate_click_data(data: Dict[str, Any]) -> bool:
    """
    Ensures click data contains valid coordinates and intervals.
    Returns True if valid, raises ValueError otherwise.
    """
    required_keys = {'x', 'y', 'interval'}
    if not all(key in data for key in required_keys):
        raise ValueError(f"Missing required keys: {required_keys - data.keys()}")

    if not isinstance(data['x'], int) or not isinstance(data['y'], int):
        raise ValueError("Coordinates must be integers")

    if not isinstance(data['interval'], (int, float)) or data['interval'] < 0.01:
        raise ValueError("Interval must be a positive number >= 0.01")

    return True

def sanitize_hotkey(hotkey: str) -> str:
    """
    Normalizes hotkey strings to prevent input errors.
    """
    sanitized = re.sub(r'[^a-zA-Z0-9+]', '', hotkey).lower()
    return sanitized

def validate_config_limits(max_clicks: int) -> int:
    """
    Clamps the click count to safe operational boundaries.
    """
    MIN_CLICKS = 1
    MAX_CLICKS = 1000000
    return max(MIN_CLICKS, min(max_clicks, MAX_CLICKS))