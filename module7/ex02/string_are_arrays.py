#!/usr/bin/env py
import sys

result = ""

if len(sys.argv) == 2:
    for char in sys.argv[1]:
        if char == "z":
            result += char

print(result or "none")