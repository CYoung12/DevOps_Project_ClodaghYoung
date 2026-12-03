
from getpass import getpass
from src.password_manager import PasswordManager


def main():
    ##Run the Secure Password Manager.

    manager = PasswordManager()

    print("==========================")
    print(" Secure Password Manager")
    print("==========================")

    password = getpass("Enter your password: ")

    if manager.check_length(password):
        print("Password meets the minimum length.")
    else:
        print("Password is too short.")
        print("Minimum length is 12 characters.")


if __name__ == "__main__":
    main()
