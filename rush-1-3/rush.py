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

    # top row: A corners, B fill
    print("A" + "B" * (x - 2) + "A")
    # middle rows
    for i in range(y - 2):
        print("B" + " " * (x - 2) + "B")
    # bottom row: C corners, B fill
    print("C" + "B" * (x - 2) + "C")
