import time
import threading
from typing import Callable, Optional

class ClickEngine:
    """
    Execution engine for high-frequency clicking tasks.
    Optimized to minimize timing drift and CPU overhead.
    """
    def __init__(self, interval: float = 0.01):
        self.interval = interval
        self.active = False
        self._worker: Optional[threading.Thread] = None

    def run(self, action_callback: Callable[[], None]) -> None:
        """
        Starts the execution loop in a separate daemon thread.
        """
        if self.active:
            return
        
        self.active = True
        self._worker = threading.Thread(
            target=self._execute_loop, 
            args=(action_callback,), 
            daemon=True
        )
        self._worker.start()

    def halt(self) -> None:
        """Stops the loop execution safely."""
        self.active = False

    def _execute_loop(self, callback: Callable) -> None:
        """
        Internal loop using high-resolution performance counters.
        Calculates wait times dynamically to compensate for execution latency.
        ""