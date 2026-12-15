#!/usr/bin/env py

table = 0
while table <= 10:
    line = "Table of " + str(table) + ":"
    i = 0
    while i <= 10:
        line += " " + str(table * i)
        i += 1
    print(line)
    table += 1