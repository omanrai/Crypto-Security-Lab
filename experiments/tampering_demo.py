#!/usr/bin/env python3
"""Show AES-GCM rejecting modified ciphertext."""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=256)
nonce = os.urandom(12)
cipher = AESGCM(key)
ciphertext = bytearray(cipher.encrypt(nonce, b"Blue team training sample", None))
ciphertext[0] ^= 1
try:
    cipher.decrypt(nonce, bytes(ciphertext), None)
    print("Unexpected: modified data was accepted.")
except Exception:
    print("Expected: authentication failed; modified data was rejected.")
