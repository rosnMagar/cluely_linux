"""
Main application class for Cluely Qt.
"""

from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QMenuBar, QStatusBar, QApplication
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction

from cluely_qt.ui.main_window import MainWindow


class CluelyApp(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cluely - Qt Desktop Application")
        self.setMinimumSize(800, 600)
        self.resize(800, 600)
        
        # Center the window on screen
        self._center_window()
        
        # Initialize the main window UI
        self.main_window = MainWindow()
        self.setCentralWidget(self.main_window)
        
        # Setup menu bar
        self._setup_menu_bar()
        
        # Setup status bar
        self._setup_status_bar()
        
        # Ensure proper close behavior
        self.setAttribute(Qt.WA_DeleteOnClose, True)
        
    def _center_window(self):
        """Center the window on the screen."""
        # Get the primary screen
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        
        # Calculate window size
        window_width = 800
        window_height = 600
        
        # Calculate position (centered on screen)
        x = (screen_geometry.width() - window_width) // 2
        y = (screen_geometry.height() - window_height) // 2
        
        # Set geometry
        self.setGeometry(x, y, window_width, window_height)
        
    def _setup_menu_bar(self):
        """Setup the application menu bar."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        new_action = QAction("&New", self)
        new_action.setShortcut("Ctrl+N")
        file_menu.addAction(new_action)
        
        open_action = QAction("&Open", self)
        open_action.setShortcut("Ctrl+O")
        file_menu.addAction(open_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self._on_exit)
        file_menu.addAction(exit_action)
        
        # Edit menu
        edit_menu = menubar.addMenu("&Edit")
        
        copy_action = QAction("&Copy", self)
        copy_action.setShortcut("Ctrl+C")
        edit_menu.addAction(copy_action)
        
        paste_action = QAction("&Paste", self)
        paste_action.setShortcut("Ctrl+V")
        edit_menu.addAction(paste_action)
        
        # View menu
        view_menu = menubar.addMenu("&View")
        
        fullscreen_action = QAction("&Fullscreen", self)
        fullscreen_action.setShortcut("F11")
        view_menu.addAction(fullscreen_action)
        
        # Help menu
        help_menu = menubar.addMenu("&Help")
        
        about_action = QAction("&About", self)
        help_menu.addAction(about_action)
        
    def _setup_status_bar(self):
        """Setup the application status bar."""
        self.statusBar().showMessage("Ready")
        
    def _on_exit(self):
        """Handle exit action."""
        QApplication.quit()
        
    def closeEvent(self, event):
        """Handle window close event."""
        QApplication.quit()
        event.accept()