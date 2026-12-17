import time
import functools
import logging

logger = logging.getLogger(__name__)

def retry_operation(max_attempts=3, delay=1.0, backoff=2.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        logger.error(f"Operation {func.__name__} failed after {max_attempts} attempts: {e}")
                        raise
                    
                    logger.warning(f"Attempt {attempt} failed for {func.__name__}: {e}. Retrying in {current_delay}s...")
                    time.sleep(current_delay)
                    current_delay *= backoff
        return wrapper
    return decorator

class NetworkProcessor:
    def __init__(self, endpoint):
        self.endpoint = endpoint

    @retry_operation(max_attempts=3, delay=0.5)
    def send_click_event(self, data):
        import urllib.request
        import json
        
        payload = json.dumps(data).encode('utf-8')
        req = urllib.request.Request(
            self.endpoint,
            data=payload,
            headers={'Content-Type': 'application/json'},
            method='POST'
        )
        
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.status == 200
