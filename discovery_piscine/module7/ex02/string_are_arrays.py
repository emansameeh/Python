#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("none")
else:
    word = sys.argv[1]
    found = False

    for char in word:
        if char == "z":
            print("z", end="")
            found = True

    if found == False:
        print("none")
    else:
        print()
