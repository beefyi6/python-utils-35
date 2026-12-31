import time
import functools
import logging

logger = logging.getLogger('python-utils-35')

def retry_operation(retries=3, delay=1.0, backoff=2.0, exceptions=(Exception,)):
    """Decorator implementing exponential backoff retry logic for network operations."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == retries:
                        logger.error(f"Operation '{func.__name__}' failed after {retries} attempts. Error: {e}")
                        raise
                    
                    logger.warning(f"Attempt {attempt}/{retries} for '{func.__name__}' failed: {e}. Retrying in {current_delay}s...")
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

class NetworkOperationManager:
    """Context manager and handler for executing robust network tasks in autoclicker sync."""
    def __init__(self, default_retries: int = 3):
        self.default_retries = default_retries

    @retry_operation(retries=3, delay=0.5)
    def send_telemetry(self, endpoint: str, data: dict) -> bool:
        # Simulate network operation for autoclicker metrics
        if not endpoint:
            raise ValueError("Invalid endpoint provided")
        return True
