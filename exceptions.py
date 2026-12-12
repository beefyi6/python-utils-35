class AutoclickerError(Exception):
    """Base exception for all autoclicker-related errors."""
    pass

class ConfigurationError(AutoclickerError):
    """Raised when the autoclicker configuration is invalid."""
    def __init__(self, message: str, field: str) -> None:
        super().__init__(f"Invalid configuration in '{field}': {message}")
        self.field = field

class HardwareInteractionError(AutoclickerError):
    """Raised when low-level input injection fails."""
    def __init__(self, message: str, code: int) -> None:
        super().__init__(f"Hardware failure (code {code}): {message}")
        self.code = code

class ClickerTimeoutError(AutoclickerError):
    """Raised when an operation exceeds the defined timeout."""
    def __init__(self, operation: str, duration: float) -> None:
        super().__init__(f"Operation '{operation}' timed out after {duration} seconds")
        self.operation = operation
        self.duration = duration