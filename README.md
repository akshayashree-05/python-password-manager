
# 🔐 Python Password Manager

A Python mini-project that demonstrates password management, encryption, modular programming and file handling.

## Features

- Add website login records
- View saved website names
- Search saved records
- Delete records
- Generate random passwords
- Encrypt locally stored data using Fernet

## Technologies Used

- Python 3
- JSON
- Cryptography
- Unittest

## Project Structure

```text
python-password-manager/
├── src/
│   ├── __init__.py
│   ├── encryption.py
│   └── password_generator.py
├── tests/
│   └── test_password_manager.py
├── password_manager.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Install the required dependency:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python password_manager.py
```

## Run Tests

```bash
python -m unittest discover -s tests
```

## Security Note

This is an educational project and is not a production-ready password vault. Do not store real passwords or sensitive credentials.

## Author

Akshayashree

