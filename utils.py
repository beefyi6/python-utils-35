import time
from typing import Dict, Any, Optional, Tuple

ALLOWED_BUTTONS = {"left", "right", "middle"}


def validate_click_params(params: Dict[str, Any]) -> Dict[str, Any]:
    """Validate and sanitize autoclicker loop configuration parameters."""
    interval = params.get("interval", 0.1)
    if not isinstance(interval, (int, float)) or interval <= 0:
        raise ValueError("Interval must be a positive number of seconds.")

    clicks = params.get("clicks", 0)
    if not isinstance(clicks, int) or clicks < 0:
        raise ValueError("Clicks count must be a non-negative integer.")

    button = str(params.get("button", "left")).lower()
    if button not in ALLOWED_BUTTONS:
        raise ValueError(f"Invalid button '{button}'. Allowed: {ALLOWED_BUTTONS}")

    coords = params.get("coords")
    if coords is not None:
        if not (isinstance(coords, (tuple, list)) and len(coords) == 2):
            raise ValueError("Coordinates must be a tuple or list of (x, y).")
        x, y = coords
        if not (isinstance(x, int) and isinstance(y, int) and x >= 0 and y >= 0):
            raise ValueError("Coordinates (x, y) must be non-negative integers.")

    return {
        "interval": float(interval),
        "clicks": clicks,
        "button": button,
        "coords": tuple(coords) if coords else None
    }


def run_click_loop(config: Dict[str, Any], click_handler=None) -> int:
    """Executes the main autoclicker processing loop using validated input."""
    validated = validate_click_params(config)
    interval = validated["interval"]
    max_clicks = validated["clicks"]
    button = validated["button"]
    coords = validated["coords"]

    completed_clicks = 0
    while max_clicks == 0 or completed_clicks < max_clicks:
        if click_handler:
            click_handler(button, coords)
        completed_clicks += 1
        time.sleep(interval)

    return completed_clicks
