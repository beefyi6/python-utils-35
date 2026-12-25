def validate_click_interval(interval: float) -> float:
    """Ensure click interval is within safe operational limits."""
    try:
        val = float(interval)
    except (TypeError, ValueError):
        raise ValueError("Click interval must be a valid number")

    if val < 0.01:
        return 0.01
    if val > 60.0:
        return 60.0
    return val


def validate_coordinates(x: int, y: int) -> tuple[int, int]:
    """Validate screen coordinate inputs for the autoclicker."""
    try:
        coord_x = int(x)
        coord_y = int(y)
    except (TypeError, ValueError):
        raise ValueError("Coordinates must be integers")

    if coord_x < 0 or coord_y < 0:
        raise ValueError("Coordinates cannot be negative")

    return coord_x, coord_y


def validate_click_count(count: int) -> int:
    """Validate total click repetitions."""
    try:
        val = int(count)
    except (TypeError, ValueError):
        raise ValueError("Click count must be an integer")

    if val < -1:
        raise ValueError("Click count must be -1 (infinite) or positive")

    return val
