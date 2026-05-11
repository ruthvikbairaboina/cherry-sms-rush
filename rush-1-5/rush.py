import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 and y == 1:
        print("B")
        return

    if x == 1:
        for i in range(y):
            print("B")
        return

    if y == 1:
        print("B" * x)
        return

    # top row: A left corner, C right corner
    print("A" + "B" * (x - 2) + "C")
    # middle rows
    for i in range(y - 2):
        print("B" + " " * (x - 2) + "B")
    # bottom row: C left corner, A right corner (flipped)
    print("C" + "B" * (x - 2) + "A")
