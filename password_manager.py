
import json
import os
from src.encryption import get_cipher
from src.password_generator import generate_password

DATA_FILE = "passwords.json"
cipher = get_cipher()


def load_data():
    if not os.path.exists(DATA_FILE):
        return {}

    try:
        with open(DATA_FILE, "rb") as file:
            encrypted = file.read()

        if not encrypted:
            return {}

        return json.loads(cipher.decrypt(encrypted).decode())

    except Exception:
        print("Unable to read saved data.")
        return {}


def save_data(data):
    encrypted = cipher.encrypt(json.dumps(data).encode())

    with open(DATA_FILE, "wb") as file:
        file.write(encrypted)


def add_password():
    website = input("Website: ").strip()
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if not website or not username or not password:
        print("All fields are required.")
        return

    data = load_data()
    data[website] = {
        "username": username,
        "password": password
    }

    save_data(data)
    print("Record saved successfully!")


def view_websites():
    data = load_data()

    if not data:
        print("No records found.")
        return

    print("\nSaved websites:")
    for website in data:
        print("-", website)


def search_password():
    website = input("Enter website to search: ").strip()
    data = load_data()

    if website in data:
        print("Username:", data[website]["username"])
        print("Password:", data[website]["password"])
    else:
        print("Website not found.")


def delete_password():
    website = input("Enter website to delete: ").strip()
    data = load_data()

    if website in data:
        del data[website]
        save_data(data)
        print("Record deleted.")
    else:
        print("Website not found.")
        
def main():
    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add password")
        print("2. View websites")
        print("3. Search password")
        print("4. Delete password")
        print("5. Generate password")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_password()
        elif choice == "2":
            view_websites()
        elif choice == "3":
            search_password()
        elif choice == "4":
            delete_password()
        elif choice == "5":
            print("Generated password:", generate_password())
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

