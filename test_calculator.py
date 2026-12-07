import pytest
from calculator import *


def test_add():
    assert add(10, 2) == 12
    assert add(2.2, 3.8) == pytest.approx(6)


def test_subtract():
    assert subtract(10, 2) == 8
    assert subtract(10.1, 8.6) == pytest.approx(1.5)


def test_multiply():
    assert multiply(10, 2) == 20
    assert multiply(5.5, 2) == 11


def test_divide():
    assert divide(10, 2) == 5
    assert divide(10, 0.5) == 20


def test_divide_zero():
    assert divide(10, 0) == "ERROR: Division by zero"
