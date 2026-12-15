#!/usr/bin/env py

import math

try:
    number = float(input("Give me a number: "))
    if not math.isfinite(number):
        raise ValueError
except ValueError:
    print("Error")
else:
    if number.is_integer():
        print("This number is an integer.")
    else:
        print("This number is a decimal.")