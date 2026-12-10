from app import add_numbers, subtract_numbers, multiply_numbers


def test_addition():
    assert add_numbers(10, 5) == 15


def test_subtraction():
    assert subtract_numbers(10, 5) == 5


def test_multiplication():
    assert multiply_numbers(10, 5) == 50