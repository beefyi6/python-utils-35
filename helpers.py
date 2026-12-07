import time
import urllib.error
import urllib.request
import logging
from typing import Callable, Any, Tuple, Type

logger = logging.getLogger(__name__)

def retry_network_op(
    max_retries: int = 3,
    backoff_factor: float = 1.5,
    exceptions: Tuple[Type[BaseException], ...] = (urllib.error.URLError, TimeoutError, ConnectionError)
) -> Callable:
    """Decorator to retry network calls with exponential backoff for autoclicker remote configs."""
    def decorator(func: Callable) -> Callable:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            retries = 0
            delay = 1.0
            while retries < max_retries:
                try:
                    return func(*args, **kwargs)
                except exceptions as err:
                    retries += 1
                    if retries >= max_retries:
                        logger.error(f"Operation {func.__name__} failed after {max_retries} attempts: {err}")
                        raise
                    logger.warning(
                        f"Network issue in {func.__name__} ({err}). Retrying in {delay:.1f}s ({retries}/{max_retries})..."
                    )
                    time.sleep(delay)
                    delay *= backoff_factor
        return wrapper
    return decorator


@retry_network_op(max_retries=3, backoff_factor=2.0)
def fetch_remote_preset(url: str, timeout: int = 5) -> str:
    """Fetch remote autoclicker macro presets or update configs."""
    req = urllib.request.Request(url, headers={'User-Agent': 'AutoClicker/3.5'})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read().decode('utf-8')
