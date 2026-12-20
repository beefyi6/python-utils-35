import json
import os
from typing import Any, Dict

DEFAULT_SETTINGS = {
    "click_interval": 0.1,
    "button": "left",
    "hotkey": "ctrl+s",
    "repeat_count": 0,
    "random_delay_range": [0.01, 0.05]
}

class ConfigLoader:
    """Loads and manages configuration for the autoclicker with safety defaults."""

    def __init__(self, filename: str = "settings.json"):
        self.filename = filename
        self.data = DEFAULT_SETTINGS.copy()

    def load(self) -> Dict[str, Any]:
        """Reads configuration from disk, creating it if it does not exist."""
        if not os.path.exists(self.filename):
            self.save()
            return self.data

        try:
            with open(self.filename, 'r') as f:
                user_data = json.load(f)
                self._apply_user_overrides(user_data)
        except (json.JSONDecodeError, IOError):
            # Maintain defaults if file is corrupted
            pass
            
        return self.data

    def _apply_user_overrides(self, user_data: Dict[str, Any]) -> None:
        """Safely merges user-defined settings with application defaults."""
        for key, default_val in DEFAULT_SETTINGS.items():
            if key in user_data:
                # Basic type validation to ensure stability
                if isinstance(user_data[key], type(default_val)):
                    self.data[key] = user_data[key]

    def save(self) -> None:
        """Persists current configuration state to a JSON file."""
        try:
            with open(self.filename, 'w') as f:
                json.dump(self.data, f, indent=4)
        except IOError as e:
            print(f"Warning: Could not save configuration: {e}")

    def get(self, key: str) -> Any:
        """Retrieves a setting value, falling back to absolute default if key missing."""
        return self.data.get(key, DEFAULT_SETTINGS.get(key))