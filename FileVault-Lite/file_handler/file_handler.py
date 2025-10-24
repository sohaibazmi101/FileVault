"""
FileHandler
-----------
Handles reading and writing files safely.
"""

import os

class FileHandler:
    def __init__(self):
        pass

    def read_file(self, filepath: str) -> bytes:
        """
        Reads a file in binary mode and returns its contents.
        Raises FileNotFoundError if the file does not exist.
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")

        with open(filepath, "rb") as f:
            data = f.read()
        return data

    def save_file(self, filepath: str, data: bytes) -> None:
        """
        Saves binary data to a file.
        Creates parent directories if they don't exist.
        """
        os.makedirs(os.path.dirname(filepath), exist_ok=True) if os.path.dirname(filepath) else None

        with open(filepath, "wb") as f:
            f.write(data)

    def file_exists(self, filepath: str) -> bool:
        """Checks if a file exists at the given path."""
        return os.path.exists(filepath)

    def delete_file(self, filepath: str) -> None:
        """Deletes a file if it exists."""
        if os.path.exists(filepath):
            os.remove(filepath)
