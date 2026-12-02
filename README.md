# python-utils-35

A high-performance, cross-platform autoclicker built with Python. This utility provides precise automation for repetitive mouse tasks with minimal system overhead.

## Features

*   **Configurable Click Rate:** Set custom intervals in milliseconds or clicks per second to match specific workflow requirements.
*   **Dynamic Hotkeys:** Start or stop automation instantly using global keyboard listeners without needing to focus the application window.
*   **Click Patterns:** Support for left, right, and middle-button automation, including randomized jitter to mimic human behavior.
*   **Lightweight Execution:** Minimal dependency footprint using `pyautogui` and `pynput` for seamless cross-platform compatibility.

## Installation

Ensure you have Python 3.8+ installed. It is recommended to use a virtual environment.

```bash
# Clone the repository
git clone https://github.com/Developer/python-utils-35.git
cd python-utils-35

# Install required dependencies
pip install -r requirements.txt
```

## Usage

You can run the autoclicker directly via the command line by specifying the click interval.

```python
# Run the clicker with a 500ms delay between clicks
python main.py --interval 0.5 --button left
```

**Global Controls:**
*   **F6**: Start/Resume autoclicking.
*   **F7**: Stop/Pause autoclicking.
*   **ESC**: Terminate the program.

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.