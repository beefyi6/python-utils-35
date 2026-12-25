[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)

# python-utils-35

`python-utils-35` is a high-performance, lightweight asynchronous auto-clicker built entirely in Python. It provides precise input automation with customizable click rates and smart safety triggers for repetitive desktop tasks.

## Features

- **Variable Click Speeds**: Configure precise CPS (clicks per second) ranging from a sluggish 1 click every 5 seconds to a blistering 100+ CPS using high-resolution timers.
- **Dynamic Hotkeys**: Toggle automation instantly using global keyboard hooks without needing to bring the target window into focus.
- **Safety Interlocks**: Built-in emergency stop functionality via mouse-movement detection to prevent runaway loops.
- **Multi-Button Support**: Bind automation sequences to left, right, or middle mouse clicks with configurable hold durations.

## Installation

Ensure you have Python 3.8 or higher installed on your system. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/Developer/python-utils-35.git
cd python-utils-35
pip install -r requirements.txt
```

*Note: Depending on your operating system, administrative or accessibility privileges may be required to simulate global mouse and keyboard events.*

## Basic Usage

Here is a quick example of how to configure and run the auto-clicker programmatically using the core utility class:

```python
from utils35 import AutoClicker

# Initialize the clicker with a target rate of 15 CPS
clicker = AutoClicker(cps=15, button="left")

# Set the global toggle hotkey
clicker.set_hotkey("F6")

print("Auto-clicker initialized. Press F6 to start/stop. Press Ctrl+C to exit.")

try:
    clicker.start()
except KeyboardInterrupt:
    clicker.stop()
    print("Exiting safely.")
```

## Contributing

Contributions are welcome! Please open an issue to discuss proposed changes or bug fixes before submitting a pull request.

## License

This project is licensed under the terms of the [MIT License](LICENSE).