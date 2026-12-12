"""Custom exception classes for the autoclicker utility library."""

from typing import Optional


class AutoClickerError(Exception):
    """Base exception class for all autoclicker errors."""

    def __init__(self, message: str, error_code: Optional[int] = None) -> None:
        super().__init__(message)
        self.message: str = message
        self.error_code: Optional[int] = error_code

    def __str__(self) -> str:
        if self.error_code is not None:
            return f"[{self.error_code}] {self.message}"
        return self.message


class ConfigurationError(AutoClickerError):
    """Raised when autoclicker configuration parameters are invalid."""

    def __init__(self, message: str, parameter: Optional[str] = None) -> None:
        super().__init__(message, error_code=101)
        self.parameter: Optional[str] = parameter


class SafetyTriggeredError(AutoClickerError):
    """Raised when emergency stop or safety boundary is triggered."""

    def __init__(self, message: str = "Safety fail-safe triggered") -> None:
        super().__init__(message, error_code=102)


class TargetNotFoundError(AutoClickerError):
    """Raised when pixel or visual target for automated clicking is missing."""

    def __init__(self, target_name: str, timeout: float) -> None:
        message = f"Target '{target_name}' not detected within {timeout:.2f} seconds"
        super().__init__(message, error_code=103)
        self.target_name: str = target_name
        self.timeout: float = timeout


class InputPermissionError(AutoClickerError):
    """Raised when system input simulation lacks required OS permissions."""

    def __init__(self, message: str = "Insufficient permissions for input simulation") -> None:
        super().__init__(message, error_code=104)
