import time
from functools import lru_cache

@lru_cache(maxsize=128)
def calculate_click_interval(cps: float) -> float:
    """Converts clicks per second to interval in seconds."""
    if cps <= 0:
        return 1.0
    return 1.0 / cps

class ClickScheduler:
    """Optimized timer for autoclick operations."""
    def __init__(self):
        self._last_tick = time.perf_counter()

    def is_ready(self, interval: float) -> bool:
        """Checks if the required interval has elapsed."""
        now = time.perf_counter()
        if now - self._last_tick >= interval:
            self._last_tick = now
            return True
        return False

def get_optimized_sleep(target_interval: float, drift: float = 0.001) -> None:
    """Precise sleep using busy-wait for short intervals."""
    start = time.perf_counter()
    while time.perf_counter() - start < target_interval - drift:
        time.sleep(0.0001)

def format_execution_stats(clicks: int, duration: float) -> str:
    """Returns formatted performance metric strings."""
    rate = clicks / duration if duration > 0 else 0
    return f"Performance: {rate:.2f} clicks/sec over {duration:.2f}s"