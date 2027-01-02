import json
import os

DEFAULT_SETTINGS = {
    "click_interval": 0.1,
    "mouse_button": "left",
    "hotkey_toggle": "f6",
    "randomize_delay": True,
    "max_clicks": 0,
    "burst_mode": False
}

class ConfigHandler:
    def __init__(self, config_path="settings.json"):
        self.config_path = config_path
        self.settings = DEFAULT_SETTINGS.copy()

    def fetch_config(self):
        """Retrieves settings from file or creates defaults if missing."""
        if not os.path.exists(self.config_path):
            self._persist_defaults()
            return self.settings

        try:
            with open(self.config_path, 'r') as file:
                loaded_data = json.load(file)
                # Update settings with file values to ensure new keys exist
                self.settings.update(loaded_data)
        except (json.JSONDecodeError, OSError):
            # Silently fallback to defaults if file is corrupted
            pass
        return self.settings

    def _persist_defaults(self):
        """Writes the current default settings to a JSON file for persistence."""
        try:
            with open(self.config_path, 'w') as file:
                json.dump(self.settings, file, indent=4)
        except OSError:
            pass

if __name__ == "__main__":
    # Example usage for testing purposes
    handler = ConfigHandler()
    active_settings = handler.fetch_config()
    print(f"Loaded settings: {active_settings}")