import time
import logging

def validate_interval(interval):
    """Ensures click interval is within safe bounds."""
    if not isinstance(interval, (int, float)):
        raise ValueError("Interval must be a numeric value.")
    if interval < 0.01:
        raise ValueError("Interval below 0.01s may cause instability.")
    return True

def run_autoclicker(interval, duration):
    """
    Main processing loop with input validation.
    Executes clicks for a specified duration.
    """
    try:
        validate_interval(interval)
        if duration <= 0:
            raise ValueError("Duration must be a positive integer.")
        
        logging.info(f"Starting autoclicker at {interval}s interval")
        end_time = time.time() + duration
        
        while time.time() < end_time:
            # Simulated click event
            print("Click!")
            time.sleep(interval)
            
    except ValueError as e:
        logging.error(f"Validation failed: {e}")
    except Exception as e:
        logging.error(f"Unexpected error during execution: {e}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    run_autoclicker(0.1, 5)