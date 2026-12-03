#!/usr/bin/env python3
"""Educational encryption lab: AES-256-GCM, ChaCha20-Poly1305 and Twofish-256."""
import os, json, base64, hashlib, hmac
from getpass import getpass
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from twofish import Twofish

OUT = Path("output")
OUT.mkdir(exist_ok=True)

def enc64(data):
    return base64.b64encode(data).decode("ascii")

def dec64(data):
    return base64.b64decode(data, validate=True)

def derive_key(password, salt, length):
    if not password:
        raise ValueError("Password cannot be empty.")
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1, dklen=length)

def encrypt_aes(data, password):
    salt, nonce = os.urandom(16), os.urandom(12)
    key = derive_key(password, salt, 32)
    return {"algorithm":"AES-256-GCM", "salt":enc64(salt), "nonce":enc64(nonce),
            "ciphertext":enc64(AESGCM(key).encrypt(nonce, data, None))}

def decrypt_aes(item, password):
    key = derive_key(password, dec64(item["salt"]), 32)
    return AESGCM(key).decrypt(dec64(item["nonce"]), dec64(item["ciphertext"]), None)

def encrypt_chacha(data, password):
    salt, nonce = os.urandom(16), os.urandom(12)
    key = derive_key(password, salt, 32)
    return {"algorithm":"ChaCha20-Poly1305", "salt":enc64(salt), "nonce":enc64(nonce),
            "ciphertext":enc64(ChaCha20Poly1305(key).encrypt(nonce, data, None))}

def decrypt_chacha(item, password):
    key = derive_key(password, dec64(item["salt"]), 32)
    return ChaCha20Poly1305(key).decrypt(dec64(item["nonce"]), dec64(item["ciphertext"]), None)

def pad(data):
    n = 16 - len(data) % 16
    return data + bytes([n]) * n

def unpad(data):
    if not data or len(data) % 16:
        raise ValueError("Invalid padded data.")
    n = data[-1]
    if not 1 <= n <= 16 or data[-n:] != bytes([n]) * n:
        raise ValueError("Invalid padding.")
    return data[:-n]

def encrypt_twofish(data, password):
    # Educational Encrypt-then-MAC: Twofish-CBC + HMAC-SHA256.
    salt, iv = os.urandom(16), os.urandom(16)
    keys = derive_key(password, salt, 64)
    cipher, mac_key = Twofish(keys[:32]), keys[32:]
    previous, blocks = iv, []
    padded = pad(data)
    for offset in range(0, len(padded), 16):
        block = padded[offset:offset+16]
        encrypted = cipher.encrypt(bytes(a ^ b for a, b in zip(block, previous)))
        blocks.append(encrypted)
        previous = encrypted
    ciphertext = b"".join(blocks)
    tag = hmac.new(mac_key, iv + ciphertext, hashlib.sha256).digest()
    return {"algorithm":"Twofish-256-CBC-HMAC-SHA256 (educational)",
            "salt":enc64(salt), "iv":enc64(iv), "ciphertext":enc64(ciphertext), "tag":enc64(tag)}

def decrypt_twofish(item, password):
    salt, iv = dec64(item["salt"]), dec64(item["iv"])
    ciphertext, tag = dec64(item["ciphertext"]), dec64(item["tag"])
    if not ciphertext or len(ciphertext) % 16:
        raise ValueError("Invalid ciphertext length.")
    keys = derive_key(password, salt, 64)
    cipher, mac_key = Twofish(keys[:32]), keys[32:]
    expected = hmac.new(mac_key, iv + ciphertext, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected):
        raise ValueError("Authentication failed: wrong password or modified data.")
    previous, plaintext = iv, bytearray()
    for offset in range(0, len(ciphertext), 16):
        block = ciphertext[offset:offset+16]
        decrypted = cipher.decrypt(block)
        plaintext.extend(a ^ b for a, b in zip(decrypted, previous))
        previous = block
    return unpad(bytes(plaintext))

ALGORITHMS = {
    "aes": (encrypt_aes, decrypt_aes),
    "chacha20": (encrypt_chacha, decrypt_chacha),
    "twofish": (encrypt_twofish, decrypt_twofish),
}

def main():
    print("=== CRYPTOGRAPHY SECURITY LAB ===")
    print("1. Encrypt a message with all three algorithms")
    print("2. Decrypt an existing JSON file")
    choice = input("Choose 1 or 2: ").strip()
    if choice == "1":
        password = getpass("Enter a lab passphrase: ")
        message = input("Text to encrypt (blank for sample): ")
        if not message:
            message = "Cybersecurity Lab: AES-256-GCM, ChaCha20-Poly1305 and Twofish."
        data = message.encode()
        for name, (encrypt, decrypt) in ALGORITHMS.items():
            item = encrypt(data, password)
            path = OUT / f"{name}.json"
            path.write_text(json.dumps(item, indent=2), encoding="utf-8")
            print(f"{item['algorithm']}: round-trip = {decrypt(item, password) == data}")
            print(f"Saved: {path}")
        print("Keep your passphrase safe. It is not stored in the JSON files.")
    elif choice == "2":
        name = input("Algorithm (aes/chacha20/twofish): ").strip().lower()
        if name not in ALGORITHMS:
            raise ValueError("Unknown algorithm.")
        path_text = input(f"JSON file path [output/{name}.json]: ").strip()
        path = Path(path_text) if path_text else OUT / f"{name}.json"
        item = json.loads(path.read_text(encoding="utf-8"))
        password = getpass("Passphrase: ")
        plaintext = ALGORITHMS[name][1](item, password)
        print("Decryption successful:")
        print(plaintext.decode("utf-8"))
    else:
        print("Choose 1 or 2.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Operation failed: {type(exc).__name__}: {exc}")
