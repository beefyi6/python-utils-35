class AutoclickerError(Exception):
    """Base exception for all autoclicker-related errors."""
    pass

class ConfigurationError(AutoclickerError):
    """Raised when the autoclicker configuration is invalid."""
    def __init__(self, message: str, field: str) -> None:
        super().__init__(f"Invalid configuration in '{field}': {message}")
        self.field = field

class InputDeviceError(AutoclickerError):
    """Raised when hardware input devices cannot be accessed."""
    def __init__(self, device_name: str, reason: str) -> None:
        super().__init__(f"Failed to access {device_name}: {reason}")
        self.device_name = device_name

class ExecutionTimeoutError(AutoclickerError):
    """Raised when a click sequence exceeds allowed duration."""
    def __init__(self, duration: float) -> None:
        super().__init__(f"Action sequence exceeded timeout of {duration}s")
        self.duration = duration

class CoordinateOutOfBoundsError(AutoclickerError):
    """Raised when target coordinates fall outside screen bounds."""
    def __init__(self, x: int, y: int) -> None:
        super().__init__(f"Coordinates ({x}, {y}) are outside the active screen area")
        self.x = x
        self.y = y