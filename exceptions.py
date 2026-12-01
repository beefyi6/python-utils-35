class AutoclickerError(Exception):
    """Base exception for the autoclicker module."""
    pass

class PerformanceThresholdExceeded(AutoclickerError):
    """Raised when click frequency exceeds safe CPU limits."""
    def __init__(self, frequency, threshold):
        self.message = f"Frequency {frequency}Hz exceeds limit {threshold}Hz"
        super().__init__(self.message)

class HardwareInteractionError(AutoclickerError):
    """Raised during mouse or keyboard driver failures."""
    pass

class ConfigurationValidationError(AutoclickerError):
    """Raised when input parameters are logically inconsistent."""
    pass

class ResourceLockError(AutoclickerError):
    """Raised when input devices are locked by system."""
    pass

def raise_if_unsafe(frequency: float, max_hz: float):
    """Validates click frequency to prevent CPU thrashing."""
    if frequency > max_hz:
        raise PerformanceThresholdExceeded(frequency, max_hz)

def handle_device_error(func):
    """Decorator for wrapping driver-level exceptions."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            raise HardwareInteractionError(f"Failed during execution: {str(e)}") from e
    return wrapper