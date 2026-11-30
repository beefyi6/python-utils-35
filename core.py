import time
import pyautogui

def validate_interval(value):
    """Ensures click interval is a non-negative float."""
    try:
        val = float(value)
        return val if val >= 0 else 0.1
    except (ValueError, TypeError):
        return 0.1

def run_autoclicker(interval, iterations):
    """
    Main processing loop with input validation.
    Executes clicks based on sanitized parameters.
    """
    # Sanitize inputs before loop execution
    safe_interval = validate_interval(interval)
    safe_iterations = int(iterations) if str(iterations).isdigit() else 10

    print(f"Starting autoclicker: {safe_iterations} iterations at {safe_interval}s")

    for i in range(safe_iterations):
        try:
            pyautogui.click()
            time.sleep(safe_interval)
        except pyautogui.FailSafeException:
            print("Fail-safe triggered. Stopping.")
            break
        except Exception as e:
            print(f"Processing error at iteration {i}: {e}")
            break

if __name__ == "__main__":
    # Example invocation with raw inputs
    run_autoclicker(interval="0.5", iterations="5")