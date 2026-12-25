import time
import threading
from collections import deque

class ClickHandler:
    """Optimized click execution handler using task queuing."""
    def __init__(self, interval=0.01):
        self.interval = interval
        self.queue = deque()
        self.running = False
        self._lock = threading.Lock()

    def enqueue_click(self, x, y):
        """Adds click coordinates to buffer for batch processing."""
        self.queue.append((x, y))

    def _process_clicks(self):
        """Executes queued clicks at fixed interval rate."""
        while self.running:
            if self.queue:
                x, y = self.queue.popleft()
                self._execute_native_click(x, y)
            time.sleep(self.interval)

    def _execute_native_click(self, x, y):
        """Placeholder for system level click integration."""
        pass

    def start(self):
        if not self.running:
            self.running = True
            self._thread = threading.Thread(target=self._process_clicks, daemon=True)
            self._thread.start()

    def stop(self):
        self.running = False
        if hasattr(self, '_thread'):
            self._thread.join()