#!/usr/bin/env py

prompt = "What you gotta say? : "
while True:
    try:
        text = input(prompt)
    except EOFError:
        break
    if text == "STOP":
        break
    prompt = "I got that! Anything else? : "