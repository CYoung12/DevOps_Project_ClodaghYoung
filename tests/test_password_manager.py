#  This file was automatically generated using Pynguin.

import pytest
import sys
import src.password_manager

password_manager_ = sys.modules["src.password_manager"]


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12
    var_0.check_password_strength(password={'aar"26TY5at!$<a^8t'})
    var_0.check_digit(password=var_0)


@pytest.mark.xfail(strict=True)
def test_1():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12
    var_0.check_uppercase(password=b'\x1e\xdbL[n\x96\xe8\xfe3"\x9by\x04<\xdeid\x02f')


@pytest.mark.xfail(strict=True)
def test_2():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12
    var_0.check_digit(password=(True, False))


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12
    var_0.check_password_strength(
        password=b"\xb5\x10b\x17\xf1R\x1be\xfbOH\xc3\x06J0\xb8\xce\xd6"
    )


@pytest.mark.xfail(strict=True)
def test_4():
    var_0 = password_manager_.PasswordManager()
    assert var_0.min_length == 12
    var_1 = lambda *args, **kwargs: False
    var_0.check_special_character(password=var_1)
