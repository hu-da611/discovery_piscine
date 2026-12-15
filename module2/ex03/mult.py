#!/usr/bin/env py
"""Multiply two numbers and report whether the result is positive, negative, or zero."""
def read_number(prompt):
    """Prompt until the user enters a valid number (int or float)."""
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            try:
                return float(text)
            except ValueError:
                print("Invalid input. Please enter a number.")


def main():
    first = read_number("Enter the first number: ")
    second = read_number("Enter the second number: ")

    result = first * second
    print(f"{first} x {second} = {result}")

    if result > 0:
        print("The result is positive.")
    elif result < 0:
        print("The result is negative.")
    else:
        print("The result is zero.")


if __name__ == "__main__":
    main()