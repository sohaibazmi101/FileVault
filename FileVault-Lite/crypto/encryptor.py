"""
FileEncryptor
-------------
Handles AES-256-GCM encryption and decryption of files.
"""

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

class FileEncryptor:
    def __init__(self):
        # AESGCM requires a 32-byte key for AES-256
        self.key_length = 32
        # 12-byte nonce is standard for GCM
        self.nonce_length = 12

    def encrypt(self, data: bytes, key: bytes) -> bytes:
        """
        Encrypts the input bytes using AES-256-GCM.
        Returns the encrypted data as bytes: nonce + ciphertext + tag
        """
        if len(key) != self.key_length:
            raise ValueError(f"Key must be {self.key_length} bytes")

        # Generate random nonce
        nonce = os.urandom(self.nonce_length)
        aesgcm = AESGCM(key)

        # Encrypt data
        ciphertext = aesgcm.encrypt(nonce, data, associated_data=None)

        # Return concatenated: nonce + ciphertext
        return nonce + ciphertext

    def decrypt(self, encrypted_data: bytes, key: bytes) -> bytes:
        """
        Decrypts the encrypted data using AES-256-GCM.
        Expects input: nonce (12 bytes) + ciphertext + tag
        Returns original plaintext bytes.
        """
        if len(key) != self.key_length:
            raise ValueError(f"Key must be {self.key_length} bytes")
        if len(encrypted_data) < self.nonce_length:
            raise ValueError("Encrypted data is too short")

        nonce = encrypted_data[:self.nonce_length]
        ciphertext = encrypted_data[self.nonce_length:]

        aesgcm = AESGCM(key)
        plaintext = aesgcm.decrypt(nonce, ciphertext, associated_data=None)
        return plaintext
