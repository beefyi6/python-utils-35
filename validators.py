from typing import Union, Optional

def validate_interval(interval: Union[int, float]) -> float:
    """Validate that the autoclicker interval is a positive number.

    Args:
        interval: Time in seconds between clicks.

    Returns:
        The validated interval as a float.

    Raises:
        ValueError: If interval is non-positive.
    """
    val = float(interval)
    if val <= 0:
        raise ValueError("Interval must be a positive number.")
    return val

def validate_coordinates(x: int, y: int) -> tuple[int, int]:
    """Validate screen coordinate constraints.

    Args:
        x: Horizontal coordinate.
        y: Vertical coordinate.

    Returns:
        A tuple of validated coordinates (x, y).

    Raises:
        ValueError: If coordinates are negative.
    """
    if x < 0 or y < 0:
        raise ValueError("Coordinates cannot be negative.")
    return (int(x), int(y))

def validate_iterations(iterations: Optional[int]) -> int:
    """Validate click iteration counts.

    Args:
        iterations: Total number of clicks, or None for infinite.

    Returns:
        The validated iteration count.
    """
    if iterations is None:
        return -1
    return max(0, int(iterations))