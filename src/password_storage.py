import sqlite3
from contextlib import closing

from src.password_manager import PasswordManager


class PasswordStorage:
    """Store password hashes in a SQLite database."""

    def __init__(self, database="passwords.db"):
        self.database = database
        self.manager = PasswordManager()

        with closing(sqlite3.connect(self.database)) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS passwords (
                    username TEXT PRIMARY KEY,
                    password_hash TEXT NOT NULL
                )
            """)
            conn.commit()

    def save_password(self, username, password):
        """Hash and store a password."""
        hashed = self.manager.hash_password(password)

        with closing(sqlite3.connect(self.database)) as conn:
            conn.execute(
                "INSERT INTO passwords VALUES (?, ?)",
                (username, hashed)
            )
            conn.commit()

    def check_password(self, username, password):
        """Check a password against the stored hash."""
        with closing(sqlite3.connect(self.database)) as conn:
            result = conn.execute(
                "SELECT password_hash FROM passwords WHERE username = ?",
                (username,)
            ).fetchone()

        if result is None:
            return False

        return self.manager.verify_password(password, result[0])