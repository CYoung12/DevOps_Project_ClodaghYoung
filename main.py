from getpass import getpass
from src.password_manager import PasswordManager


def main():
    """Run the Secure Password Manager."""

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

        if not manager.check_length(password):
            print("Password must be at least 12 characters long.")  

        if not manager.check_uppercase(password):
            print("Password must contain at least one uppercase letter.")   

        if not manager.check_lowercase(password):
            print("Password must contain at least one lowercase letter.")   

        if not manager.check_digit(password):
            print("Password must contain at least one digit.")

        if not manager.check_special_character(password):
            print("Password must contain at least one special character.")

        


if __name__ == "__main__":
    main()
