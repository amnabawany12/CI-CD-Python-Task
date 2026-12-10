=
def add_numbers(a, b):
    return a - b  # Intentional mistake


def subtract_numbers(a, b):
    return a - b


def multiply_numbers(a, b):
    return a * b


if __name__ == "__main__":
    print("Simple Python Calculator")
    print("Addition:", add_numbers(10, 5))
    print("Subtraction:", subtract_numbers(10, 5))
    print("Multiplication:", multiply_numbers(10, 5))
