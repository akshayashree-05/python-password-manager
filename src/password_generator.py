
import secrets
import string


def generate_password(length=16):
    characters = string.ascii_letters + string.digits + string.punctuation

    if length < 8:
        raise ValueError("Password length must be at least 8.")

    password = ''.join(
        secrets.choice(characters) for _ in range(length)
    )

    return password


if __name__ == "__main__":
    print("Generated Password:", generate_password())
