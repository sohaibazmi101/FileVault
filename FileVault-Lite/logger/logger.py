"""
Logger
------
Simple logging utility for FileVault-Lite.
"""

import os
from datetime import datetime

class Logger:
    def __init__(self, log_file="filevault.log"):
        self.log_file = log_file
        # Ensure log directory exists
        log_dir = os.path.dirname(log_file)
        if log_dir:
            os.makedirs(log_dir, exist_ok=True)

    def log(self, message: str):
        """
        Writes a timestamped message to the log file.
        Format: [YYYY-MM-DD HH:MM:SS] message
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{timestamp}] {message}\n"

        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(entry)
        print(entry.strip())  # Optional: print to console for debugging
