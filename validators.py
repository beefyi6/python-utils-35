from typing import Any, Tuple, Union


def validate_coordinates(x: Any, y: Any) -> Tuple[int, int]:
    """Validate and sanitize screen coordinates for the autoclicker.

    Args:
        x: The horizontal screen position.
        y: The vertical screen position.

    Returns:
        Tuple[int, int]: Validated integer coordinates.

    Raises:
        ValueError: If coordinates are out of bounds or invalid types.
    """
    try:
        coord_x = int(x)
        coord_y = int(y)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Coordinates must be integers, got ({x}, {y})") from exc

    if coord_x < 0 or coord_y < 0:
        raise ValueError(f"Coordinates cannot be negative: ({coord_x}, {coord_y})")

    return coord_x, coord_y


def validate_delay(delay: Any) -> float:
    """Validate click interval delay ensuring it is positive.

    Args:
        delay: The time interval between clicks in seconds.

    Returns:
        float: Validated float delay.

    Raises:
        ValueError: If delay is negative or not a valid number.
    """
    try:
        delay_float = float(delay)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Delay must be a numeric value, got {delay}") from exc

    if delay_float < 0.001:
        raise ValueError(f"Delay must be at least 0.001 seconds, got {delay_float}")

    return delay_float


def validate_clicks(clicks: Union[int, str]) -> int:
    """Validate the total number of click iterations.

    Args:
        clicks: The number of clicks or -1 for infinite.

    Returns:
        int: Validated click count.

    Raises:
        ValueError: If click count is invalid.
    """
    try:
        count = int(clicks)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Click count must be an integer, got {clicks}") from exc

    if count == -1:
        return -1

    if count <= 0:
        raise ValueError(f"Click count must be positive or -1 for infinite, got {count}")

    return count
