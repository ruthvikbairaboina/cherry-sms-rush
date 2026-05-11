import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 and y == 1:
        print("o")
        return

    if x == 1:
        for i in range(y):
            print("o")
        return

    if y == 1:
        print("o" + "-" * (x - 2) + "o")
        return

    # top row
    print("o" + "-" * (x - 2) + "o")
    # middle rows
    for i in range(y - 2):
        print("|" + " " * (x - 2) + "|")
    # bottom row
    print("o" + "-" * (x - 2) + "o")
