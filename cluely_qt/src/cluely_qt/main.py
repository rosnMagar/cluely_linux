"""
Main entry point for the Cluely Qt application.
"""

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

from cluely_qt.core.app import CluelyApp


def main():
    """Main entry point for the application."""
    # Enable high DPI scaling
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    
    app = QApplication(sys.argv)
    app.setApplicationName("Cluely")
    app.setApplicationVersion("0.1.0")
    app.setOrganizationName("Cluely")
    
    # Create and show the main application window
    cluely_app = CluelyApp()
    cluely_app.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
