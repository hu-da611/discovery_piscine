#!/usr/bin/env py

try:
    number = int(input("Enter a number "))
except ValueError:
    print("Error")
else:
    for i in range(10):
        print(i, "x", number, "=", i * number)