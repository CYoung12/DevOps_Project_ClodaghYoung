#  This file was automatically generated using Pynguin.
# Tests refined to use appropriate password inputs.

import sys
import src.password_manager

password_manager_ = sys.modules["src.password_manager"]


def test_0():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12

    result = var_0.check_password_strength(password="Tester12345?")
    assert all(result.values()) is True


def test_1():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12
    assert var_0.check_uppercase(password="Testing") is True


def test_2():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12
    assert var_0.check_digit(password="Testing123") is True


def test_3():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12

    result = var_0.check_password_strength(password="hello")
    assert all(result.values()) is False


def test_4():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12
    assert var_0.check_special_character(password="Testing?") is True

def test_short_password():
    manager = password_manager_.PasswordManager()
    assert manager.check_length("Test1!") is False


def test_empty_password():
    manager = password_manager_.PasswordManager()
    result = manager.check_password_strength("")
    assert not any(result.values())


def test_missing_uppercase():
    manager = password_manager_.PasswordManager()
    assert manager.check_uppercase("testing12345!") is False


def test_missing_lowercase():
    manager = password_manager_.PasswordManager()
    assert manager.check_lowercase("TESTING12345!") is False


def test_missing_digit():
    manager = password_manager_.PasswordManager()
    assert manager.check_digit("TestingPassword!") is False


def test_missing_special_character():
    manager = password_manager_.PasswordManager()
    assert manager.check_special_character("Testing123456") is False


def test_exact_minimum_length():
    manager = password_manager_.PasswordManager()
    assert manager.check_length("Tester12345?") is True