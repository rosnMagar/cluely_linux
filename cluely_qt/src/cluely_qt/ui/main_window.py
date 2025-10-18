"""
Main window UI components.
"""

from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextEdit, QSplitter, QTreeWidget, QListWidget
from PySide6.QtCore import Qt


class MainWindow(QWidget):
    """Main window widget."""
    
    def __init__(self):
        super().__init__()
        self._setup_ui()
        
    def _setup_ui(self):
        """Setup the main window UI."""
        layout = QVBoxLayout()
        
        # Header
        header_layout = QHBoxLayout()
        title_label = QLabel("Cluely Qt Application")
        title_label.setStyleSheet("font-size: 18px; font-weight: bold;")
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        # Action buttons
        self.connect_button = QPushButton("Connect")
        self.connect_button.clicked.connect(self._on_connect_clicked)
        header_layout.addWidget(self.connect_button)
        
        self.settings_button = QPushButton("Settings")
        self.settings_button.clicked.connect(self._on_settings_clicked)
        header_layout.addWidget(self.settings_button)
        
        layout.addLayout(header_layout)
        
        # Main content area
        splitter = QSplitter(Qt.Horizontal)
        
        # Left panel - File tree
        left_panel = QWidget()
        left_layout = QVBoxLayout()
        left_layout.addWidget(QLabel("Files"))
        
        self.file_tree = QTreeWidget()
        self.file_tree.setHeaderLabel("Project Files")
        left_layout.addWidget(self.file_tree)
        
        left_panel.setLayout(left_layout)
        splitter.addWidget(left_panel)
        
        # Center panel - Main content
        center_panel = QWidget()
        center_layout = QVBoxLayout()
        center_layout.addWidget(QLabel("Main Content"))
        
        self.content_text = QTextEdit()
        self.content_text.setPlaceholderText("Enter your content here...")
        center_layout.addWidget(self.content_text)
        
        center_panel.setLayout(center_layout)
        splitter.addWidget(center_panel)
        
        # Right panel - Properties/Info
        right_panel = QWidget()
        right_layout = QVBoxLayout()
        right_layout.addWidget(QLabel("Properties"))
        
        self.properties_list = QListWidget()
        self.properties_list.addItem("Status: Ready")
        self.properties_list.addItem("Mode: Normal")
        self.properties_list.addItem("Connection: None")
        right_layout.addWidget(self.properties_list)
        
        right_panel.setLayout(right_layout)
        splitter.addWidget(right_panel)
        
        # Set splitter proportions
        splitter.setSizes([200, 400, 200])
        
        layout.addWidget(splitter)
        self.setLayout(layout)
        
    def _on_connect_clicked(self):
        """Handle connect button click."""
        self.properties_list.clear()
        self.properties_list.addItem("Status: Connecting...")
        self.properties_list.addItem("Mode: Connecting")
        self.properties_list.addItem("Connection: Attempting...")
        
        # Simulate connection
        self.properties_list.clear()
        self.properties_list.addItem("Status: Connected")
        self.properties_list.addItem("Mode: Active")
        self.properties_list.addItem("Connection: Established")
        
    def _on_settings_clicked(self):
        """Handle settings button click."""
        self.content_text.append("Settings clicked - Feature coming soon!")