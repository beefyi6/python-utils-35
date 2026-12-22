import json
import os
from typing import Dict, Any

class ClickerDataProcessor:
    """Handles loading, saving, and validation of autoclicker configuration data."""
    
    DEFAULT_CONFIG = {
        "clicks_per_second": 10,
        "hotkey": "F6",
        "button": "left",
        "hold_mode": False
    }

    def __init__(self, filepath: str = "config.json") -> None:
        self.filepath = filepath

    def load_data(self) -> Dict[str, Any]:
        """Loads clicker settings from JSON file, falling back to defaults."""
        if not os.path.exists(self.filepath):
            return self.DEFAULT_CONFIG.copy()
        
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {**self.DEFAULT_CONFIG, **data}
        except (json.JSONDecodeError, IOError):
            return self.DEFAULT_CONFIG.copy()

    def save_data(self, data: Dict[str, Any]) -> bool:
        """Saves current clicker settings to JSON file safely."""
        try:
            validated = self._validate_data(data)
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(validated, f, indent=4)
            return True
        except IOError:
            return False

    def _validate_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Ensures all configuration values fall within acceptable ranges."""
        clean_data = self.DEFAULT_CONFIG.copy()
        
        cps = data.get("clicks_per_second")
        if isinstance(cps, (int, float)) and 0.1 <= cps <= 1000:
            clean_data["clicks_per_second"] = float(cps)
            
        hotkey = data.get("hotkey")
        if isinstance(hotkey, str) and len(hotkey) > 0:
            clean_data["hotkey"] = hotkey.upper()
            
        button = data.get("button")
        if button in ["left", "right", "middle"]:
            clean_data["button"] = button
            
        hold_mode = data.get("hold_mode")
        if isinstance(hold_mode, bool):
            clean_data["hold_mode"] = hold_mode
            
        return clean_data
