import json
import os

DEFAULT_CONFIG = {
    "cps": 10,
    "hotkey": "f6",
    "hold_time": 0.05,
    "sound_enabled": False,
    "randomization": 0.1
}

class ConfigLoader:
    def __init__(self, filepath="config.json"):
        self.filepath = filepath
        self.settings = DEFAULT_CONFIG.copy()
        self.load()

    def load(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r") as f:
                    user_data = json.load(f)
                    self.settings.update(user_data)
            except (json.JSONDecodeError, IOError):
                pass

    def save(self):
        try:
            with open(self.filepath, "w") as f:
                json.dump(self.settings, f, indent=4)
        except IOError:
            pass

    def get(self, key):
        return self.settings.get(key, DEFAULT_CONFIG.get(key))

    def set(self, key, value):
        self.settings[key] = value
        self.save()
