#!/usr/bin/env python3
"""
Simple script to run the Cluely Qt application.
This is a convenience script for development.
"""

import sys
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from cluely_qt.main import main

if __name__ == "__main__":
    main()
