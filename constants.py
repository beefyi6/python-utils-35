class AutoclickerConstants:
    DEFAULT_CPS = 10
    MAX_CPS = 100
    MIN_CPS = 1
    DEFAULT_HOTKEY = 'F6'
    TOGGLE_HOTKEY = 'F7'
    MOUSE_BUTTON_LEFT = 'left'
    MOUSE_BUTTON_RIGHT = 'right'
    MOUSE_BUTTON_MIDDLE = 'middle'
    CONFIG_FILE_NAME = 'autoclicker_config.json'
    MAX_RECORDING_ACTIONS = 10000

    @classmethod
    def get_valid_buttons(cls) -> list[str]:
        return [
            cls.MOUSE_BUTTON_LEFT,
            cls.MOUSE_BUTTON_RIGHT,
            cls.MOUSE_BUTTON_MIDDLE,
        ]

    @classmethod
    def validate_cps(cls, cps: int) -> int:
        return max(cls.MIN_CPS, min(cps, cls.MAX_CPS))
