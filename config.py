import json
import os

DEFAULT_CONFIG = {
    "interval": 0.1,
    "button": "left",
    "repeat": 0,
    "hotkey": "f6"
}

def load_config(filepath: str = "config.json") -> dict:
    """
    Loads configuration from a JSON file, falling back
    to default settings if the file is missing.
    """
    if not os.path.exists(filepath):
        return DEFAULT_CONFIG.copy()

    try:
        with open(filepath, "r") as f:
            user_config = json.load(f)
            # Merge user config with defaults
            return {**DEFAULT_CONFIG, **user_config}
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG.copy()

def save_config(config: dict, filepath: str = "config.json") -> bool:
    """
    Persists the current configuration to disk.
    """
    try:
        with open(filepath, "w") as f:
            json.dump(config, f, indent=4)
        return True
    except IOError:
        return False