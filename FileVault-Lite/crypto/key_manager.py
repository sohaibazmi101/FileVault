"""
KeyManager
----------
Derives cryptographic keys from user passwords using PBKDF2-HMAC-SHA256.
"""

import os
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

class KeyManager:
    def __init__(self):
        self.key_length = 32       # 32 bytes = AES-256
        self.iterations = 100_000  # Number of PBKDF2 iterations
        self.backend = default_backend()

    def derive_key(self, password: str, salt: bytes = None) -> tuple[bytes, bytes]:
        """
        Derives a 32-byte AES key from a password.
        If salt is not provided, generates a new random 16-byte salt.
        Returns: (key, salt)
        """
        if salt is None:
            salt = os.urandom(16)

        # PBKDF2HMAC using SHA256
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=self.key_length,
            salt=salt,
            iterations=self.iterations,
            backend=self.backend
        )

        key = kdf.derive(password.encode())
        return key, salt

    def verify_key(self, password: str, key: bytes, salt: bytes) -> bool:
        """
        Verifies that a password corresponds to the given key and salt.
        Returns True if valid, False otherwise.
        """
        from cryptography.exceptions import InvalidKey

        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=self.key_length,
            salt=salt,
            iterations=self.iterations,
            backend=self.backend
        )

        try:
            kdf.verify(password.encode(), key)
            return True
        except InvalidKey:
            return False
