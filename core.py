import json
import os
from typing import Dict, Any

CONFIG_PATH = "clicker_data.json"

def load_clicker_profile(profile_name: str) -> Dict[str, Any]:
    """Reads click settings from the local storage file."""
    if not os.path.exists(CONFIG_PATH):
        return {"interval": 0.1, "button": "left", "enabled": False}

    with open(CONFIG_PATH, "r") as f:
        data = json.load(f)
        return data.get(profile_name, {})

def save_clicker_profile(profile_name: str, settings: Dict[str, Any]) -> None:
    """Persists current autoclicker configuration to disk."""
    data = {}
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, "r") as f:
            data = json.load(f)

    data[profile_name] = settings
    
    with open(CONFIG_PATH, "w") as f:
        json.dump(data, f, indent=4)

def validate_settings(settings: Dict[str, Any]) -> bool:
    """Ensures interval is within safety boundaries."""
    interval = settings.get("interval", 1.0)
    return isinstance(interval, (int, float)) and interval >= 0.01