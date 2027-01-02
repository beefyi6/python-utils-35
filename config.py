import json
import os
from typing import Dict, Any

DEFAULT_CONFIG = {
    "cps": 10,
    "hotkey": "f6",
    "hold_duration": 0.05,
    "randomization": 0.02,
    "toggle_mode": True
}

class ConfigManager:
    def __init__(self, filename: str = "autoclicker_config.json") -> None:
        self.filename = filename
        self.config: Dict[str, Any] = DEFAULT_CONFIG.copy()
        self.load_config()

    def load_config(self) -> None:
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    user_data = json.load(f)
                    self.config.update(user_data)
            except (json.JSONDecodeError, IOError):
                pass

    def save_config(self) -> None:
        try:
            with open(self.filename, "w") as f:
                json.dump(self.config, f, indent=4)
        except IOError:
            pass

    def get(self, key: str) -> Any:
        return self.config.get(key, DEFAULT_CONFIG.get(key))

    def set(self, key: str, value: Any) -> None:
        self.config[key] = value
        self.save_config()
