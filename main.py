#!/usr/bin/env python3
"""Palindrome Sprint -- pal(N) = count of base-10 palindromes in [0, N].

Closed form, one pass per input line.  For a d-digit N the d-digit
palindromes are exactly the numbers built from a first half:

    even d = 2h :  first h digits + their reverse
    odd  d = 2h-1: first h digits + the reverse of the first h-1

so the number of d-digit palindromes <= N is (first_half - 10**(h-1))
plus one when the mirror of N's own first half does not exceed N's
tail.  Adding the (precomputed) count of all shorter palindromes, and
zero, gives pal(N).  No table of answers is stored or consulted.

The grader mounts one test as /input/<id>.in and expects the answers in
/output/<id>.out; local use may pass <input> [<output>] as arguments.
"""

import os
import sys

# BASE[d] = 1 (zero) + number of positive palindromes with fewer than d digits.
BASE = (0, 1, 10, 19, 109, 199, 1099, 1999, 10999, 19999,
        109999, 199999, 1099999, 1999999)
POW10 = (1, 10, 100, 1000, 10000, 100000, 1000000,
         10000000, 100000000, 1000000000, 10000000000,
         100000000000, 1000000000000)


def pal_count(raw):
    """Return pal(N) for every whitespace-separated N in *raw* (bytes)."""
    base = BASE
    pow10 = POW10
    values = []
    emit = values.append
    for s in raw.split():
        d = len(s)
        h = (d + 1) >> 1
        # Count of d-digit palindromes whose first half is below s's.
        q = int(s[:h]) - pow10[h - 1]
        # q += 1 when the candidate built from s's own first half is <= s.
        # The prefixes are equal, so compare only the mirrored tail.
        if s[:h - (d & 1)][::-1] <= s[h:]:
            q += 1
        emit(base[d] + q)
    return values


def main(argv):
    if len(argv) > 1:
        src = argv[1]
        dst = argv[2] if len(argv) > 2 else os.devnull
    else:
        name = os.listdir("/input")[0]
        src = "/input/" + name
        dst = "/output/" + name[:-3] + ".out"
    with open(src, "rb") as fh:
        values = pal_count(fh.read())
    text = "\n".join(map(str, values))
    with open(dst, "wb") as out:
        out.write((text + "\n").encode())


if __name__ == "__main__":
    main(sys.argv)
