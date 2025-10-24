"""
Widgets
-------
Custom reusable GUI components for FileVault-Lite
"""

from PyQt5.QtWidgets import QPushButton

class FancyButton(QPushButton):
    def __init__(self, text):
        super().__init__(text)
        self.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border-radius: 5px;
                padding: 6px 12px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
