import random
import time
from typing import Tuple


def get_random_delay(base_interval: float, variance: float = 0.15) -> float:
    """Calculate a randomized delay around a base interval to simulate human clicking."""
    min_delay = max(0.001, base_interval * (1.0 - variance))
    max_delay = base_interval * (1.0 + variance)
    return random.uniform(min_delay, max_delay)


def sleep_with_jitter(base_interval: float, variance: float = 0.15) -> None:
    """Pause execution for a randomized interval to humanize clicking speed."""
    delay = get_random_delay(base_interval, variance)
    time.sleep(delay)


def cps_to_interval(cps: float) -> float:
    """Convert target clicks per second (CPS) into seconds per click."""
    if cps <= 0:
        raise ValueError("Clicks per second must be greater than zero.")
    return 1.0 / cps


def randomize_coordinates(x: int, y: int, radius: int = 3) -> Tuple[int, int]:
    """Apply a small offset to target screen coordinates to evade pixel-perfect detection."""
    if radius <= 0:
        return x, y
    offset_x = random.randint(-radius, radius)
    offset_y = random.randint(-radius, radius)
    return x + offset_x, y + offset_y
