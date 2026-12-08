import time
import threading
from typing import Callable

class ClickerCore:
    def __init__(self, interval: float):
        self.interval = interval
        self.running = False
        self._lock = threading.Lock()
        # Caching the sleep function reference for performance
        self._sleep = time.sleep

    def start_loop(self, click_action: Callable[[], None]) -> None:
        """Runs the clicking cycle with minimized overhead."""
        self.running = True
        # Using local references to avoid attribute lookup costs in tight loops
        local_sleep = self._sleep
        interval = self.interval
        
        while self.running:
            start_time = time.perf_counter()
            click_action()
            
            # Calculate remaining time to keep frequency precise
            elapsed = time.perf_counter() - start_time
            sleep_time = interval - elapsed
            
            if sleep_time > 0:
                local_sleep(sleep_time)

    def stop(self) -> None:
        with self._lock:
            self.running = False

    def update_interval(self, new_interval: float) -> None:
        with self._lock:
            self.interval = new_interval