# Cluely Qt Desktop Application

A modern Qt-based desktop application built with PySide6 and Python.

## Features

- Modern Qt6-based user interface
- Modular architecture with clear separation of concerns
- Configurable settings
- Extensible design for future features

## Project Structure

```
cluely_qt/
├── src/
│   └── cluely_qt/
│       ├── __init__.py
│       ├── main.py              # Application entry point
│       ├── core/                # Core application logic
│       │   ├── __init__.py
│       │   └── app.py           # Main application class
│       ├── ui/                  # User interface components
│       │   ├── __init__.py
│       │   └── main_window.py   # Main window UI
│       ├── models/              # Data models and business logic
│       │   └── __init__.py
│       └── utils/               # Utility functions
│           └── __init__.py
├── tests/                       # Test modules
│   └── __init__.py
├── config/                      # Configuration files
│   └── settings.py
├── assets/                      # Static assets
│   ├── icons/
│   └── images/
├── docs/                        # Documentation
├── requirements.txt             # Python dependencies
├── setup.py                     # Package setup
└── README.md                    # This file
```

## Installation

1. Install Python 3.8 or higher
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Development Setup

1. Install in development mode:
   ```bash
   pip install -e .
   ```

2. Run the application:
   ```bash
   python -m cluely_qt.main
   # or
   cluely-qt
   ```

## Configuration

The application can be configured through environment variables:

- `CLUELY_API_URL`: Backend API URL (default: http://localhost:8080)
- `LOG_LEVEL`: Logging level (default: INFO)
- `EXCLUDE_FROM_SCREEN_SHARE`: Prevent window from appearing in screen shares (default: true)
- `WINDOW_STAYS_ON_TOP`: Keep window on top of other applications (default: true)

## Dependencies

- PySide6: Qt6 Python bindings
- requests: HTTP client library
- python-dotenv: Environment variable management

## License

MIT License
