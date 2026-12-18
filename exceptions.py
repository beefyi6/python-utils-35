import time
import functools
import logging

logger = logging.getLogger(__name__)

class NetworkError(Exception):
    """Base exception for network-related failures."""
    pass

def retry_operation(max_attempts=3, delay=2.0):
    """Decorator for retrying network operations on failure."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except (NetworkError, Exception) as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        logger.error(f"Operation failed after {max_attempts} attempts")
                        raise
                    
                    logger.warning(f"Attempt {attempts} failed: {e}. Retrying in {delay}s...")
                    time.sleep(delay)
            return None
        return wrapper
    return decorator

# Example usage marker for developer reference
# @retry_operation(max_attempts=3, delay=1.0)
# def fetch_remote_config():
#     pass