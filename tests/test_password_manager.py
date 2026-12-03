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