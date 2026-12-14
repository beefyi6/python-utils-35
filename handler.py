import json
import os
from typing import Dict, Any

CONFIG_FILE = 'clicker_data.json'

def save_click_profile(data: Dict[str, Any]) -> bool:
    """Persists autoclicker coordinates and delay settings to disk."""
    try:
        with open(CONFIG_FILE, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except (IOError, TypeError):
        return False

def load_click_profile() -> Dict[str, Any]:
    """Retrieves stored click settings from the JSON configuration."""
    if not os.path.exists(CONFIG_FILE):
        return {"interval": 0.1, "coords": [0, 0], "enabled": False}

    try:
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def validate_profile(data: Dict[str, Any]) -> bool:
    """Checks schema validity for clicker configuration dictionary."""
    required = ['interval', 'coords', 'enabled']
    return all(key in data for key in required) and isinstance(data['coords'], list)