# SPDX-License-Identifier: MIT
"""First-to-pass even-square sum: parse once, square only the evens.

Reads space-separated integers from stdin (one line, possibly hundreds
of thousands of them, negatives included) and writes the sum of the
squares of the even integers. Empty input sums to 0. The parity test
x & 1 is exact for negative evens too (-4 & 1 == 0 in Python).
"""

import sys


def main():
    # split() on bytes handles any run of whitespace between numbers.
    data = sys.stdin.buffer.read().split()
    total = sum(x * x for x in map(int, data) if not x & 1)
    sys.stdout.write(str(total))


if __name__ == "__main__":
    main()
