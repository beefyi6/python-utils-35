class AutoclickerError(Exception):
    """Base exception for the python-utils-35 package."""
    pass

class HardwareInteractionError(AutoclickerError):
    """Raised when input simulation fails at the OS level."""
    pass

class ConfigurationError(AutoclickerError):
    """Raised when user-provided settings are invalid."""
    pass

class ProcessNotFoundError(AutoclickerError):
    """Raised when target process for clicking is missing."""
    pass

def raise_if_none(value, message, exception_type=AutoclickerError):
    """Utility to validate that a required object exists."""
    if value is None:
        raise exception_type(message)

def validate_coordinate(x, y):
    """Ensures coordinates are within reasonable display bounds."""
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        raise ConfigurationError(f"Coordinates must be numeric, got {type(x)}, {type(y)}")
    if x < 0 or y < 0:
        raise ConfigurationError(f"Coordinates cannot be negative: {x}, {y}")