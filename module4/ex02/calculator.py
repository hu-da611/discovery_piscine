#!/usr/bin/env py


def clean(value):
    """Show whole-number floats without the trailing .0 (5.0 -> 5)."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def read_number(prompt):
    text = input(prompt)
    try:
        return int(text)
    except ValueError:
        return float(text)


try:
    first = read_number("Give me the first number: ")
    second = read_number("Give me the second number: ")
except ValueError:
    print("Error")
else:
    print("Thank you!")
    print(first, "+", second, "=", clean(first + second))
    print(first, "-", second, "=", clean(first - second))
    if second == 0:
        print(first, "/", second, "= Error (division by zero)")
    else:
        print(first, "/", second, "=", clean(first / second))
    print(first, "*", second, "=", clean(first * second))