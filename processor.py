import time
import pyautogui
from typing import Tuple

def move_and_click(x: int, y: int, button: str = 'left', delay: float = 0.1) -> None:
    """Move mouse to coordinates and perform a click action."""
    pyautogui.moveTo(x, y)
    time.sleep(delay)
    pyautogui.click(button=button)

def perform_drag(start: Tuple[int, int], end: Tuple[int, int], duration: float = 0.5) -> None:
    """Execute a drag operation from start to end coordinates."""
    pyautogui.moveTo(start[0], start[1])
    pyautogui.dragTo(end[0], end[1], duration=duration, button='left')

def wait_for_cooldown(seconds: float) -> None:
    """Standardized delay for autoclicker operations."""
    if seconds > 0:
        time.sleep(seconds)

def get_screen_center() -> Tuple[int, int]:
    """Retrieve the current screen center coordinates."""
    width, height = pyautogui.size()
    return (width // 2, height // 2)

def safety_break(threshold: float = 0.05) -> None:
    """Emergency pause if mouse moves unexpectedly."""
    initial_pos = pyautogui.position()
    time.sleep(threshold)
    if pyautogui.position() != initial_pos:
        raise InterruptedError("Mouse movement detected during locked operation")