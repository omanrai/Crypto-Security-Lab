#!/usr/bin/env python3
"""Guess a toy password from a deliberately tiny candidate list."""
import hashlib, os, time

password = "cat7"  # Toy secret only; never use this as a real password.
salt = os.urandom(16)
target = hashlib.sha256(salt + password.encode()).digest()
candidates = ["cat1", "cat2", "cat3", "cat4", "cat5", "cat6", "cat7", "cat8"]
start = time.perf_counter()
for count, candidate in enumerate(candidates, 1):
    digest = hashlib.sha256(salt + candidate.encode()).digest()
    if digest == target:
        print(f"Found toy password: {candidate}")
        print(f"Guesses: {count}; elapsed: {time.perf_counter()-start:.6f}s")
        break
print("Toy search-space demonstration only; this does not crack AES keys.")
