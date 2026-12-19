from getpass import getpass
from src.password_manager import PasswordManager
from src.password_storage import PasswordStorage
import sqlite3

def main():
    """Run the Secure Password Manager."""

    manager = PasswordManager()
    storage = PasswordStorage()
    last_generated_password = None

    while True:
        print("==========================")
        print(" Secure Password Manager")
        print("==========================")
        print("1. Check Password Strength")
        print("2. Generate Secure Password")
        print("3. Store Password Securely")
        print("4. Verify Stored Password")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            password = getpass("Enter your password: ")
            result = manager.check_password_strength(password)

            if all(result.values()):
                print("Password is strong.")
            else:
                print("Password is weak. Please consider the following:")
                if not result["length"]:
                    print(" - Password must be at least 12 characters long.")
                if not result["uppercase"]:
                    print(" - Password must contain at least one uppercase letter.")
                if not result["lowercase"]:
                    print(" - Password must contain at least one lowercase letter.")
                if not result["digit"]:
                    print(" - Password must contain at least one digit.")
                if not result["special_character"]:
                    print(" - Password must contain at least one special character.")

        elif choice == "2":
            try:
                length = int(input("Enter desired password length: "))

                last_generated_password = manager.generate_password(length)

                print("Password generated successfully. You can use it in option 3.")

            except ValueError as e:
                print(e)

        elif choice == "3":
            username = input("Enter username: ").strip()

            use_generated = False

            if last_generated_password is not None:
                answer = input(
                    "Use your last generated password? (Y/n): "
                ).lower().strip()

                use_generated = answer in ("", "y", "yes")

            if use_generated:
                password = last_generated_password
            else:
                password = getpass("Enter password to store: ")

            if not username:
                print("Username cannot be empty.")

            elif not all(manager.check_password_strength(password).values()):
                print("Please choose a stronger password.")

            else:
                try:
                    storage.save_password(username, password)
                    print("Password stored securely.")

                    if use_generated:
                        last_generated_password = None

                except sqlite3.IntegrityError:
                    print("Username already exists.")

        elif choice == "4":
            username = input("Enter username: ")
            password = getpass("Enter password: ")

            if storage.check_password(username, password):
                print("Password verified successfully.")
            else:
                print("Invalid username or password.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()
