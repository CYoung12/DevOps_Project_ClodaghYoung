import hashlib
import secrets
import string
import hmac

class PasswordManager:
    """Manages password checking, generation and security."""

    def __init__(self):
        self.min_length = 12

    def check_length(self, password):
        """Check if a password meets the minimum length."""
        return len(password) >= self.min_length

    def check_uppercase(self, password):
        """Check if a password contains at least one uppercase letter."""
        return any(char.isupper() for char in password)

    def check_lowercase(self, password):
        """Check if a password contains at least one lowercase letter."""
        return any(char.islower() for char in password)

    def check_digit(self, password):
        """Check if a password contains at least one digit."""
        return any(char.isdigit() for char in password)

    def check_special_character(self, password):
        """Check if a password contains at least one special character."""
        special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
        return any(char in special_characters for char in password) 

    def check_password_strength(self, password):
        """Check the overall strength of a password based on various criteria."""
        length_check = self.check_length(password)
        uppercase_check = self.check_uppercase(password)
        lowercase_check = self.check_lowercase(password)
        digit_check = self.check_digit(password)
        special_character_check = self.check_special_character(password)

        return {
            "length": length_check,
            "uppercase": uppercase_check,
            "lowercase": lowercase_check,
            "digit": digit_check,
            "special_character": special_character_check
        }   

    def generate_password(self, length=12):
        """Generate a secure random password."""

        if length < self.min_length:
            raise ValueError("Password must be at least 12 characters.")

        characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        while True:
            password = "".join(
                secrets.choice(characters)
                for _ in range(length)
            )

            result = self.check_password_strength(password)

            if all(result.values()):
                return password

    def hash_password(self, password):
        """Generate a salted password hash."""
        salt = secrets.token_bytes(16)

        hashed = hashlib.pbkdf2_hmac(
            "sha256", password.encode(), salt, 600000
        )

        return salt.hex() + ":" + hashed.hex()

    def verify_password(self, password, stored_hash):
        """Verify a password against its stored hash."""
        try:
            salt_hex, hash_hex = stored_hash.split(":")
            salt = bytes.fromhex(salt_hex)
            expected = bytes.fromhex(hash_hex)
        except ValueError:
            return False

        hashed = hashlib.pbkdf2_hmac(
            "sha256", password.encode(), salt, 600000
        )

        return hmac.compare_digest(hashed, expected)
