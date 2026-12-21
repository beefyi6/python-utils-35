import random
import time
from typing import Tuple, Union

def calculate_human_delay(base_delay: float, variance: float = 0.1) -> float:
    """Calculates a randomized delay to simulate human reaction times."""
    min_delay = max(0.01, base_delay - variance)
    max_delay = base_delay + variance
    return random.uniform(min_delay, max_delay)

def sleep_with_jitter(duration: float, jitter_percent: float = 0.15):
    """Sleeps for a duration with a small random jitter applied."""
    variation = duration * jitter_percent
    actual_sleep = calculate_human_delay(duration, variation)
    time.sleep(actual_sleep)

def apply_jitter_to_point(x: int, y: int, radius: int = 2) -> Tuple[int, int]:
    """Adds a small random offset to screen coordinates to mimic human clicking."""
    offset_x = random.randint(-radius, radius)
    offset_y = random.randint(-radius, radius)
    return x + offset_x, y + offset_y

def clamp_coordinate(value: int, min_val: int, max_val: int) -> int:
    """Ensures a coordinate stays within defined screen boundaries."""
    return max(min_val, min(value, max_val))

def parse_click_interval(interval_ms: Union[int, float]) -> float:
    """Converts millisecond interval input into seconds for timing operations."""
    return max(0.0, float(interval_ms) / 1000.0)

def is_within_bounds(x: int, y: int, width: int, height: int) -> bool:
    """Validates if target coordinates are within the screen resolution."""
    return 0 <= x < width and 0 <= y < height