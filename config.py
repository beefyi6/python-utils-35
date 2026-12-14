import json
import os

# Default configuration for the autoclicker
DEFAULT_CONFIG = {
    "cps": 10,
    "hotkey": "f6",
    "button": "left",
    "hold_time": 0.01,
    "toggle_mode": True
}

def load_config(filepath="config.json"):
    """Load configuration from file or return defaults."""
    config = DEFAULT_CONFIG.copy()
    
    if os.path.exists(filepath):
        try:
            with open(filepath, "r") as f:
                user_config = json.load(f)
                # Update defaults with user-provided values
                config.update(user_config)
        except (json.JSONDecodeError, IOError):
            # Fall back to defaults if file is corrupted or unreadable
            pass
            
    return config

def save_config(config, filepath="config.json"):
    """Save current configuration to file."""
    try:
        with open(filepath, "w") as f:
            json.dump(config, f, indent=4)
    except IOError:
        pass
