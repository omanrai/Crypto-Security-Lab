# Cryptography Security Lab

Beginner-friendly Python exercises covering symmetric encryption,
authenticated encryption, password-based key derivation, ciphertext integrity,
and defensive security concepts.

> **Educational use only.** Not a production encryption product. The manually
> assembled Twofish example is unaudited.

## Algorithms

| Construction | Key size | Purpose |
|---|---:|---|
| AES-256-GCM | 256-bit | Authenticated encryption |
| ChaCha20-Poly1305 | 256-bit | Authenticated stream-cipher construction |
| Twofish-256-CBC-HMAC-SHA256 | 256-bit cipher key | Educational block-cipher and encrypt-then-MAC example |

Keys are derived from a passphrase with Scrypt and a random salt. Fresh random
nonces or IVs are generated for each encryption. JSON files contain ciphertext
and the public parameters needed for decryption, not the passphrase.

## Project structure

```text
crypto-security-lab/
├── .github/workflows/tests.yml
├── experiments/
│   ├── tampering_demo.py
│   └── weak_password_demo.py
├── reports/report-template.md
├── tests/test_crypto_lab.py
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── crypto_lab.py
├── requirements-dev.txt
└── requirements.txt
```

## Requirements

Python 3.10+ on Kali Linux, Ubuntu, Debian, macOS, or Windows.

## Install on Kali Linux / Ubuntu

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip git -y
git clone https://github.com/YOUR-USERNAME/crypto-security-lab.git
cd crypto-security-lab
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Replace `YOUR-USERNAME` after creating your GitHub repository.

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the lab

```bash
python crypto_lab.py
```

Choose `1` to encrypt a message with all three constructions. The program
creates `output/aes.json`, `output/chacha20.json`, and `output/twofish.json`.

Choose `2` to decrypt a JSON file. Select the matching algorithm and enter
the same passphrase. Incorrect passwords or modified authenticated ciphertext
should fail.

## Run experiments

```bash
python experiments/weak_password_demo.py
python experiments/tampering_demo.py
```

The weak-password script searches a deliberately tiny toy candidate list; it
does not crack encryption keys. The tampering script modifies AES-GCM data and
shows authentication failure.

## Run tests

```bash
pip install -r requirements-dev.txt
python -m pytest -v
```

GitHub Actions runs tests on pushes and pull requests with Python 3.10, 3.11,
and 3.12.

## Publish to GitHub

1. Create a GitHub repository named `crypto-security-lab`.
2. Extract this ZIP and open a terminal in the extracted directory.
3. Run:

```bash
git init
git add .
git status
git commit -m "Initial commit: cryptography security lab"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/crypto-security-lab.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your actual GitHub username. Review `git status`
before committing; do not include secrets or private data.

Suggested repository description:

> Educational Python lab demonstrating AES-256-GCM, ChaCha20-Poly1305,
> Twofish, Scrypt key derivation, and ciphertext integrity testing.

Suggested topics: `python`, `cryptography`, `cybersecurity`, `aes-256`,
`chacha20`, `twofish`, `blue-team`.

## Portfolio description

**Cryptography Security Lab | Python**

Built an educational cryptography lab comparing AES-256-GCM,
ChaCha20-Poly1305, and Twofish-256. Demonstrated Scrypt-based key derivation,
encryption/decryption workflows, integrity verification, toy password guessing,
and ciphertext tampering detection.

## Security limitations

- AES-GCM and ChaCha20-Poly1305 use authenticated-encryption implementations
  from the `cryptography` library.
- Never reuse a nonce with the same key for AES-GCM or ChaCha20-Poly1305.
- Scrypt parameters are demonstration settings, not a production recommendation.
- The Twofish example manually implements CBC, PKCS#7 padding, and HMAC-SHA256.
  It is educational code and has not been independently audited.
- For production, use maintained, reviewed cryptographic libraries and
  established key-management practices.
- Brute-forcing real 256-bit keys is not a realistic exercise in this project.
