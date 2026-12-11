def validate_click_params(interval, iterations):
    """Ensures input values meet operational constraints."""
    if not isinstance(interval, (int, float)) or interval < 0.01:
        raise ValueError("Interval must be a float or int >= 0.01 seconds.")
    
    if not isinstance(iterations, int) or (iterations != -1 and iterations < 1):
        raise ValueError("Iterations must be a positive integer or -1 for infinite.")
    
    return True

def sanitize_coordinates(x, y):
    """Validates screen coordinate ranges."""
    if not all(isinstance(val, int) for val in [x, y]):
        raise TypeError("Coordinates must be integers.")
    
    if x < 0 or y < 0:
        raise ValueError("Coordinates cannot be negative.")
    
    return (x, y)

def validate_button_input(button):
    """Checks validity of mouse button string identifiers."""
    valid_buttons = ['left', 'right', 'middle']
    if button.lower() not in valid_buttons:
        raise ValueError(f"Button must be one of {valid_buttons}")
    return button.lower()