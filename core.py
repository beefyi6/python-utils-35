import random
import time
import pyautogui

# Configure pyautogui safety settings
pyautogui.FAILSAFE = True

def get_random_offset(radius: int = 3) -> int:
    """Generates a small integer offset for mouse positions to simulate human variance."""
    return random.randint(-radius, radius)

def human_delay(min_ms: int = 150, max_ms: int = 600):
    """Simulates human-like pause between automated actions."""
    delay_seconds = random.uniform(min_ms / 1000.0, max_ms / 1000.0)
    time.sleep(delay_seconds)

def move_and_click(x: int, y: int, jitter: int = 2):
    """
    Moves mouse to target coordinates with slight jitter and performs a click.
    
    Args:
        x: target horizontal coordinate
        y: target vertical coordinate
        jitter: maximum pixel offset from the exact point
    """
    target_x = x + get_random_offset(jitter)
    target_y = y + get_random_offset(jitter)

    # Use a varied duration for movement to appear more natural
    move_duration = random.uniform(0.15, 0.45)
    pyautogui.moveTo(target_x, target_y, duration=move_duration)
    
    # Small delay before the actual click event to simulate reaction time
    human_delay(50, 150)
    pyautogui.click()

def click_sequence(points: list, repeat: int = 1):
    """
    Executes a sequence of clicks on a list of (x, y) tuples.
    
    Args:
        points: List of coordinate tuples
        repeat: Number of times to repeat the entire sequence
    """
    for _ in range(repeat):
        for pt in points:
            if not isinstance(pt, (tuple, list)) or len(pt) < 2:
                continue
            move_and_click(pt[0], pt[1])
            human_delay(400, 1200)

if __name__ == "__main__":
    # Basic usage example for coordinate-based automation
    sample_points = [(500, 500), (600, 400)]
    print("Utility library loaded. Safe-mode enabled (move mouse to corner to abort).")