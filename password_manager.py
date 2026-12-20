
import json
import os
from cryptography.fernet import Fernet

KEY_FILE = "secret.key"
DATA_FILE = "passwords.json"


def load_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as file:
            return file.read()

    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as file:
        file.write(key)
    return key


key = load_key()
cipher = Fernet(key)


def add_password():
    website = input("Website: ")
    username = input("Username: ")
    password = input("Password: ")

    data = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "rb") as file:
            encrypted = file.read()
            if encrypted:
                data = json.loads(cipher.decrypt(encrypted))

    data[website] = {
        "username": username,
        "password": password
    }

    encrypted = cipher.encrypt(json.dumps(data).encode())

    with open(DATA_FILE, "wb") as file:
        file.write(encrypted)

    print("Password saved!")


def main():
    while True:
        print("\n--- PASSWORD MANAGER ---")
        print("1. Add password")
        print("2. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
