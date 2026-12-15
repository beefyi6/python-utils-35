class AutoClickerError(Exception):
    """Base exception for all auto-clicker related errors."""
    pass

class ClickLimitExceededError(AutoClickerError):
    """Raised when the maximum number of clicks has been exceeded."""
    def __init__(self, limit: int):
        super().__init__(f"Click limit of {limit} reached.")
        self.limit = limit

class InvalidCoordinatesError(AutoClickerError):
    """Raised when screen coordinates are out of bounds or invalid."""
    def __init__(self, x: int, y: int):
        super().__init__(f"Invalid coordinates: ({x}, {y}).")
        self.x = x
        self.y = y

class IntervalTooShortError(AutoClickerError):
    """Raised when the click interval is below the safe threshold."""
    def __init__(self, interval: float, minimum: float):
        super().__init__(f"Interval {interval}s is too short. Minimum is {minimum}s.")
        self.interval = interval
        self.minimum = minimum

class TargetNotFoundError(AutoClickerError):
    """Raised when a visual target or template cannot be located on screen."""
    def __init__(self, target_name: str):
        super().__init__(f"Target element '{target_name}' not found on screen.")
        self.target_name = target_name
