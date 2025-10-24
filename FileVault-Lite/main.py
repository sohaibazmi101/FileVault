"""
FileVault-Lite
--------------
Main entry point of the application.

Responsibilities:
- Initialize core components (Mediator, FileHandler, Encryptor, KeyManager, Logger)
- Launch the main GUI window (PyQt5)
"""

import sys
from PyQt5.QtWidgets import QApplication
from mediator import Mediator
from crypto.encryptor import FileEncryptor
from crypto.key_manager import KeyManager
from file_handler.file_handler import FileHandler
from gui.main_window import MainWindow
from logger.logger import Logger
# Optional ML import
# from ml.password_model import PasswordStrengthML


def main():
    """Application entry point."""

    # Initialize PyQt application
    app = QApplication(sys.argv)

    # Initialize core backend components
    file_handler = FileHandler()
    encryptor = FileEncryptor()
    key_manager = KeyManager()
    logger = Logger(log_file="filevault.log")

    # Optional ML model
    # ml_model = PasswordStrengthML(model_path="ml/password_strength_model.pkl")
    ml_model = None

    # Create Mediator and connect all modules
    mediator = Mediator(
        gui=None,  # GUI not created yet
        file_handler=file_handler,
        encryptor=encryptor,
        key_manager=key_manager,
        logger=logger,
        ml_model=ml_model
    )

    # Initialize GUI and connect to mediator
    main_window = MainWindow(mediator)
    mediator.gui = main_window  # circular reference for communication

    # Show main window
    main_window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
