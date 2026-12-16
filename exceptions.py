class AutoclickerError(Exception):
    """Base exception for all python-utils-35 errors."""
    pass

class ClickError(AutoclickerError):
    """Raised when mouse clicking operation fails."""
    def __init__(self, x: int, y: int, reason: str):
        self.x = x
        self.y = y
        self.reason = reason
        super().__init__(f"Failed to click at ({x}, {y}): {reason}")

class InvalidIntervalError(AutoclickerError):
    """Raised when click interval is out of acceptable range."""
    def __init__(self, interval: float, min_val: float = 0.001):
        self.interval = interval
        self.min_val = min_val
        super().__init__(f"Invalid interval {interval}s. Must be >= {min_val}s.")

class TargetNotFoundError(AutoclickerError):
    """Raised when visual target on screen cannot be located."""
    def __init__(self, target_name: str):
        self.target_name = target_name
        super().__init__(f"Target image or region '{target_name}' not found on screen.")

class ConfigurationError(AutoclickerError):
    """Raised when config parameters are invalid or missing."""
    def __init__(self, param: str, details: str):
        self.param = param
        self.details = details
        super().__init__(f"Configuration error for '{param}': {details}")
