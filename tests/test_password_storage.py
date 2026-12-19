from src.password_storage import PasswordStorage


def test_save_password(tmp_path):
    storage = PasswordStorage(tmp_path / "test.db")
    storage.save_password("student", "Secure123!")

    assert storage.check_password("student", "Secure123!")


def test_wrong_password(tmp_path):
    storage = PasswordStorage(tmp_path / "test.db")
    storage.save_password("student", "Secure123!")

    assert not storage.check_password("student", "WrongPassword")


def test_unknown_user(tmp_path):
    storage = PasswordStorage(tmp_path / "test.db")

    assert not storage.check_password("unknown", "Secure123!")


def test_unique_salt(tmp_path):
    storage = PasswordStorage(tmp_path / "test.db")
    manager = storage.manager

    assert manager.hash_password("Secure123!") != manager.hash_password("Secure123!")