import base64
import pytest
from crypto_lab import (
    encrypt_aes, decrypt_aes, encrypt_chacha, decrypt_chacha,
    encrypt_twofish, decrypt_twofish,
)

PAIRS = [(encrypt_aes, decrypt_aes), (encrypt_chacha, decrypt_chacha),
         (encrypt_twofish, decrypt_twofish)]

@pytest.mark.parametrize("encrypt,decrypt", PAIRS)
def test_encrypt_decrypt_round_trip(encrypt, decrypt):
    msg, password = b"Crypto lab test message", "correct horse battery staple"
    assert decrypt(encrypt(msg, password), password) == msg

@pytest.mark.parametrize("encrypt,decrypt", PAIRS)
def test_wrong_password_fails(encrypt, decrypt):
    with pytest.raises(Exception):
        decrypt(encrypt(b"test", "right password"), "wrong password")

def test_aes_ciphertext_tampering_fails():
    item = encrypt_aes(b"integrity test", "test password")
    raw = bytearray(base64.b64decode(item["ciphertext"]))
    raw[0] ^= 1
    item["ciphertext"] = base64.b64encode(raw).decode()
    with pytest.raises(Exception):
        decrypt_aes(item, "test password")
