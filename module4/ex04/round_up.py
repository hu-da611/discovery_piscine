#!/usr/bin/env py

import math

try:
    number = float(input("Give me a number: "))
    print(math.ceil(number))
except (ValueError, OverflowError):
    print("Error")