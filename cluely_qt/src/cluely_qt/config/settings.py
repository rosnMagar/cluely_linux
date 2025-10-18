"""
Application configuration settings.
"""

import os
from pathlib import Path

# Application paths
APP_DIR = Path(__file__).parent.parent
SRC_DIR = APP_DIR / "src"
ASSETS_DIR = APP_DIR / "assets"

# Application settings
APP_NAME = "Cluely Qt"
APP_VERSION = "0.1.0"
APP_AUTHOR = "Your Name"

# Window settings
DEFAULT_WINDOW_WIDTH = 800
DEFAULT_WINDOW_HEIGHT = 600
MIN_WINDOW_WIDTH = 600
MIN_WINDOW_HEIGHT = 400

# API settings (if connecting to the .NET backend)
API_BASE_URL = os.getenv("CLUELY_API_URL", "http://localhost:8080")
API_TIMEOUT = 30

# Logging settings
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = APP_DIR / "logs" / "cluely_qt.log"

# Privacy settings
EXCLUDE_FROM_SCREEN_SHARE = os.getenv("EXCLUDE_FROM_SCREEN_SHARE", "true").lower() == "true"
WINDOW_STAYS_ON_TOP = os.getenv("WINDOW_STAYS_ON_TOP", "true").lower() == "true"
