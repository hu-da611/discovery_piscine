#!/usr/bin/env py

try:
    number = int(input("Enter a number less than 25 "))
except ValueError:
    print("Error")
else:
    if number > 25:
        print("Error")
    else:
        while number <= 25:
            print("Inside the loop, my variable is", number)
            number += 1