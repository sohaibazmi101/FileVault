"""
MainWindow
----------
PyQt5 main window, hosts EncryptScreen and DecryptScreen.
"""

from PyQt5.QtWidgets import QMainWindow, QWidget, QStackedLayout, QVBoxLayout, QPushButton, QLabel, QHBoxLayout
from gui.encrypt_screen import EncryptScreen
from gui.decrypt_screen import DecryptScreen

class MainWindow(QMainWindow):
    def __init__(self, mediator):
        super().__init__()
        self.mediator = mediator
        self.setWindowTitle("FileVault-Lite 🔐")
        self.setGeometry(200, 200, 600, 400)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layouts
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        # Navigation buttons
        nav_layout = QHBoxLayout()
        self.encrypt_btn = QPushButton("Encrypt File")
        self.decrypt_btn = QPushButton("Decrypt File")
        nav_layout.addWidget(self.encrypt_btn)
        nav_layout.addWidget(self.decrypt_btn)
        main_layout.addLayout(nav_layout)

        # Status label
        self.status_label = QLabel("")
        main_layout.addWidget(self.status_label)

        # Stacked layout for screens
        self.stacked_layout = QStackedLayout()
        main_layout.addLayout(self.stacked_layout)

        # Screens
        self.encrypt_screen = EncryptScreen(mediator)
        self.decrypt_screen = DecryptScreen(mediator)
        self.stacked_layout.addWidget(self.encrypt_screen)
        self.stacked_layout.addWidget(self.decrypt_screen)

        # Connect buttons
        self.encrypt_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.encrypt_screen))
        self.decrypt_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.decrypt_screen))

    # Method for Mediator to update status
    def update_status(self, message):
        self.status_label.setText(message)

    # Method for Mediator to update password strength meter
    def update_password_meter(self, strength):
        self.status_label.setText(f"Password strength: {strength}")
