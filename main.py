from getpass import getpass
from src.password_manager import PasswordManager


def main():
    """Run the Secure Password Manager."""

    manager = PasswordManager()
    while True:
        print("==========================")
        print(" Secure Password Manager")
        print("==========================")
        print("1. Check Password Strength")
        print("2. Generate Secure Password")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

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
                length = int(input("Enter desired password length (minimum 12): "))
                password = manager.generate_password(length)
                print(f"Generated secure password: {password}")
            except ValueError as e:
                print(e)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
