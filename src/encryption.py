
import os
from cryptography.fernet import Fernet

KEY_FILE = "secret.key"


def load_key():
    """Load an existing encryption key or create a new one."""
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as file:
            return file.read()

    key = Fernet.generate_key()

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    return key


def get_cipher():
    """Return a Fernet encryption object."""
    return Fernet(load_key())
