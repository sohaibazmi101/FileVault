"""
EncryptScreen
-------------
UI screen to select and encrypt a file.
"""

from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QFileDialog, QVBoxLayout

class EncryptScreen(QWidget):
    def __init__(self, mediator):
        super().__init__()
        self.mediator = mediator

        layout = QVBoxLayout()
        self.setLayout(layout)

        # File selection
        self.file_label = QLabel("Select file to encrypt:")
        layout.addWidget(self.file_label)
        self.file_path_input = QLineEdit()
        layout.addWidget(self.file_path_input)
        self.browse_btn = QPushButton("Browse")
        layout.addWidget(self.browse_btn)
        self.browse_btn.clicked.connect(self.browse_file)

        # Password input
        self.password_label = QLabel("Enter password:")
        layout.addWidget(self.password_label)
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_input)

        # Connect live password strength
        self.password_input.textChanged.connect(self.check_strength)

        # Encrypt button
        self.encrypt_btn = QPushButton("Encrypt")
        layout.addWidget(self.encrypt_btn)
        self.encrypt_btn.clicked.connect(self.encrypt_file)

    def browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select file")
        if file_path:
            self.file_path_input.setText(file_path)

    def encrypt_file(self):
        filepath = self.file_path_input.text()
        password = self.password_input.text()

        if not filepath or not password:
            self.mediator.gui.update_status("Please select a file and enter a password.")
            return

        encrypted_path = self.mediator.encrypt_file(filepath, password)
        if encrypted_path:
            self.file_path_input.clear()
            self.password_input.clear()
            self.mediator.gui.update_status(f"File encrypted: {encrypted_path}")

    def check_strength(self):
        password = self.password_input.text()
        if password:
            strength = self.mediator.check_password_strength(password)
            self.mediator.gui.update_password_meter(strength)
        else:
            self.mediator.gui.update_password_meter("")
