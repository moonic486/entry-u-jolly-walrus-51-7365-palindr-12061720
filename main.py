#!/usr/bin/env python3
"""Palindrome Sprint -- pal(N) = count of base-10 palindromes in [0, N].

Closed form, one pass per input line.  N is never above 10**12, so it has
at most 13 digits.  For a d-digit N the d-digit palindromes are exactly
the numbers built from a first half:

    even d = 2h :  first h digits + their reverse
    odd  d = 2h-1: first h digits + the reverse of the first h-1

so the number of d-digit palindromes <= N is (first_half - 10**(h-1))
plus one when the mirror of N's own first half does not exceed N's
tail.  Adding the (precomputed) count of all shorter palindromes, and
zero, gives pal(N).  No table of answers is stored or consulted.

Each digit count gets its own branch so every slice bound, power of ten
and shorter-count constant is folded at compile time, which is measurably
faster than computing them from len() for each of up to 120,000 lines.

The grader mounts one test as /input/<id>.in and expects the answers in
/output/<id>.out; local use may pass <input> [<output>] as arguments.
"""

import os
import sys


def pal_count(raw):
    """Return pal(N) for every whitespace-separated N in *raw* (bytes)."""
    values = []
    emit = values.append
    for s in raw.split():
        d = len(s)
        if d >= 7:
            if d >= 10:
                if d == 12:
                    q = int(s[:6]) - 100000
                    if s[5::-1] <= s[6:]:
                        q += 1
                    emit(1099999 + q)
                elif d == 11:
                    q = int(s[:6]) - 100000
                    if s[4::-1] <= s[6:]:
                        q += 1
                    emit(199999 + q)
                elif d == 10:
                    q = int(s[:5]) - 10000
                    if s[4::-1] <= s[5:]:
                        q += 1
                    emit(109999 + q)
                else:  # d == 13, only N == 10**12
                    q = int(s[:7]) - 1000000
                    if s[5::-1] <= s[7:]:
                        q += 1
                    emit(1999999 + q)
            else:
                if d == 9:
                    q = int(s[:5]) - 10000
                    if s[3::-1] <= s[5:]:
                        q += 1
                    emit(19999 + q)
                elif d == 8:
                    q = int(s[:4]) - 1000
                    if s[3::-1] <= s[4:]:
                        q += 1
                    emit(10999 + q)
                else:  # d == 7
                    q = int(s[:4]) - 1000
                    if s[2::-1] <= s[4:]:
                        q += 1
                    emit(1999 + q)
        else:
            if d >= 4:
                if d == 6:
                    q = int(s[:3]) - 100
                    if s[2::-1] <= s[3:]:
                        q += 1
                    emit(1099 + q)
                elif d == 5:
                    q = int(s[:3]) - 100
                    if s[1::-1] <= s[3:]:
                        q += 1
                    emit(199 + q)
                else:  # d == 4
                    q = int(s[:2]) - 10
                    if s[1::-1] <= s[2:]:
                        q += 1
                    emit(109 + q)
            else:
                if d == 3:
                    q = int(s[:2]) - 10
                    if s[0::-1] <= s[2:]:
                        q += 1
                    emit(19 + q)
                elif d == 2:
                    q = int(s[:1]) - 1
                    if s[0::-1] <= s[1:]:
                        q += 1
                    emit(10 + q)
                else:  # d == 1
                    emit(int(s) + 1)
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
