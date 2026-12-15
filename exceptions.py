class AutoclickerError(Exception):
    """Base exception class for the autoclicker."""
    pass

class ClickExecutionError(AutoclickerError):
    """Raised when underlying OS click simulation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code

class ConfigurationValidationError(AutoclickerError):
    """Raised when input parameters are out of bounds."""
    pass

class PerformanceThresholdExceeded(AutoclickerError):
    """Raised when execution interval is too low for system."""
    pass

# Optimized exception mapping for core loop
EXCEPTION_MAP = {
    'os_failure': ClickExecutionError,
    'invalid_config': ConfigurationValidationError,
    'throttle_limit': PerformanceThresholdExceeded
}

def raise_optimized(error_type, message, code=None):
    """Direct mapping to exception types to avoid stack bloat."""
    exc_class = EXCEPTION_MAP.get(error_type, AutoclickerError)
    if code:
        raise exc_class(message, code)
    raise exc_class(message)