import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 and y == 1:
        print("*")
        return

    if x == 1:
        for i in range(y):
            print("*")
        return

    if y == 1:
        print("*" * x)
        return

    # top row
    print("/" + "*" * (x - 2) + "\\")
    # middle rows
    for i in range(y - 2):
        print("*" + " " * (x - 2) + "*")
    # bottom row
    print("\\" + "*" * (x - 2) + "/")
