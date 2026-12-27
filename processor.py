import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def validate_inputs(interval, duration):
    """Ensures inputs are within logical ranges."""
    if not isinstance(interval, (int, float)) or interval < 0.01:
        raise ValueError("Interval must be a float >= 0.01 seconds.")
    if not isinstance(duration, (int, float)) or duration <= 0:
        raise ValueError("Duration must be a positive number.")
    return True

def process_clicks(interval, duration):
    """
    Executes the autoclicking logic with input validation.
    """
    try:
        validate_inputs(interval, duration)
        start_time = time.time()
        logger.info(f"Starting autoclicker for {duration}s at {interval}s interval.")
        
        while time.time() - start_time < duration:
            # Simulated click event
            time.sleep(interval)
            
        logger.info("Autoclicker task completed successfully.")
    except ValueError as e:
        logger.error(f"Validation error: {e}")
    except KeyboardInterrupt:
        logger.warning("Process interrupted by user.")

if __name__ == '__main__':
    # Example usage for the main loop
    process_clicks(0.5, 5.0)