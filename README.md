# python-utils-35

`python-utils-35` is a high-performance, cross-platform autoclicker library built to handle repetitive GUI tasks with minimal system overhead. It provides a clean, asynchronous API for automating mouse events while maintaining precision control over click intervals and trigger keys.

## Features

*   **Asynchronous Engine:** Utilizes non-blocking execution to ensure the host script remains responsive during click sequences.
*   **Precision Timing:** Supports microsecond-level delay configuration for high-frequency input automation.
*   **Dynamic Hotkeys:** Built-in listener system to start, stop, or pause automation sequences using keyboard interrupts.
*   **Coordinate-Specific Clicks:** Easily target precise X/Y screen coordinates or toggle "current cursor" mode for dynamic interaction.

## Installation

Ensure you have Python 3.8+ installed. You can install the package directly via pip:

```bash
pip install python-utils-35
```

If you prefer to install from source:

```bash
git clone https://github.com/Developer/python-utils-35.git
cd python-utils-35
pip install -r requirements.txt
python setup.py install
```

## Usage

This snippet demonstrates how to initialize the autoclicker and bind it to a specific keyboard hotkey:

```python
from utils35 import AutoClicker

# Initialize with a 0.5-second interval
clicker = AutoClicker(interval=0.5)

# Start clicking when 'f9' is pressed
clicker.set_hotkey('f9')

# Execute
print("Press F9 to start clicking...")
clicker.run()
```

## License

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

This project is licensed under the terms of the MIT license. See the [LICENSE](LICENSE) file for details.