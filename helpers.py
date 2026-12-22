import json
import os
from typing import Dict, Any

def save_click_profile(profile_name: str, data: Dict[str, Any]) -> bool:
    """Persist autoclicker configuration to a local JSON file."""
    try:
        directory = 'profiles'
        if not os.path.exists(directory):
            os.makedirs(directory)
        
        filepath = os.path.join(directory, f"{profile_name}.json")
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except (IOError, TypeError):
        return False

def load_click_profile(profile_name: str) -> Dict[str, Any]:
    """Load autoclicker configuration from a local JSON file."""
    filepath = os.path.join('profiles', f"{profile_name}.json")
    if not os.path.exists(filepath):
        return {}
    
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError):
        return {}

def validate_click_settings(settings: Dict[str, Any]) -> bool:
    """Ensure required click parameters are present and valid."""
    required_keys = {'interval', 'button', 'click_type'}
    if not all(key in settings for key in required_keys):
        return False
    
    if not isinstance(settings['interval'], (int, float)) or settings['interval'] < 0.01:
        return False
        
    return True