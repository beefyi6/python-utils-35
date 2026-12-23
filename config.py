import json
import os
import logging

DEFAULT_CONFIG = {
    "interval": 0.1,
    "button": "left",
    "repeat": 0
}

def load_config(filepath: str) -> dict:
    """Loads and validates configuration from a JSON file."""
    if not os.path.exists(filepath):
        logging.warning(f"Config file {filepath} not found, using defaults.")
        return DEFAULT_CONFIG

    try:
        with open(filepath, 'r') as f:
            config = json.load(f)
            
        # Validate structure and data types
        if not isinstance(config, dict):
            raise ValueError("Config must be a JSON object.")
            
        validated = {
            "interval": float(config.get("interval", 0.1)),
            "button": str(config.get("button", "left")),
            "repeat": int(config.get("repeat", 0))
        }
        
        if validated["interval"] < 0.001:
            raise ValueError("Interval too low, must be >= 0.001.")
            
        return validated
        
    except (json.JSONDecodeError, ValueError, TypeError) as e:
        logging.error(f"Invalid configuration file: {e}. Using defaults.")
        return DEFAULT_CONFIG

if __name__ == "__main__":
    # Example usage for testing config integrity
    logging.basicConfig(level=logging.INFO)
    settings = load_config("settings.json")
    print(f"Loaded settings: {settings}")