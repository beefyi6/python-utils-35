import time
import random
from typing import Tuple

class InputHandler:
    """
    Handles coordinate manipulation and timing for human-like interactions.
    """

    def __init__(self, screen_res: Tuple[int, int] = (1920, 1080)):
        self.screen_width, self.screen_height = screen_res

    def calculate_jittered_pos(self, x: int, y: int, radius: int = 5) -> Tuple[int, int]:
        """
        Calculates a random coordinate within a small radius of the target.
        """
        offset_x = random.randint(-radius, radius)
        offset_y = random.randint(-radius, radius)
        
        final_x = max(0, min(self.screen_width, x + offset_x))
        final_y = max(0, min(self.screen_height, y + offset_y))
        
        return final_x, final_y

    def get_sleep_duration(self, base_delay: float, variance: float = 0.1) -> float:
        """
        Generates a randomized sleep duration to avoid detection.
        """
        low = base_delay * (1 - variance)
        high = base_delay * (1 + variance)
        return random.uniform(low, high)

    def perform_action_pause(self, seconds: float = 0.5):
        """
        Suspends execution for a randomized period.
        """
        time.sleep(self.get_sleep_duration(seconds))

    def is_within_bounds(self, x: int, y: int) -> bool:
        """
        Validates if coordinates are clickable on the current screen.
        """
        return 0 <= x <= self.screen_width and 0 <= y <= self.screen_height