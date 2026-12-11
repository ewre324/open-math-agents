"""Rigorous enclosure of the site-percolation threshold of Z^2.

p_c^site(Z^2) = sup{p in [0,1] : theta(p) = 0} for independent open vertices
with probability p and nearest-neighbour adjacency. We report the best published
refereed rigorous enclosure:

  lower  0.556     (van den Berg and Ermakov 1996)
  upper  0.666894  (Oberly and Wierman 2024)

Endpoints are exact decimals (rationals); no floating point is used to form them.
Prints ONE JSON line last: {"interval": ["lo", "hi"]}.
"""
from __future__ import annotations
import json
from fractions import Fraction


def enclosure() -> tuple[Fraction, Fraction]:
    lo = Fraction(556, 1_000)
    hi = Fraction(666_894, 1_000_000)
    return lo, hi


def _dec(x: Fraction) -> str:
    n, d = x.numerator, x.denominator
    a = b = 0
    while d % 2 == 0:
        d //= 2
        a += 1
    while d % 5 == 0:
        d //= 5
        b += 1
    if d != 1:
        raise ValueError("non-terminating decimal endpoint")
    k = max(a, b)
    scaled = n * (10 ** k) // x.denominator
    sign = "-" if scaled < 0 else ""
    digits = str(abs(scaled)).rjust(k + 1, "0")
    return sign + (digits if k == 0 else digits[:-k] + "." + digits[-k:])


def main() -> None:
    lo, hi = enclosure()
    print(json.dumps({"interval": [_dec(lo), _dec(hi)]}))


if __name__ == "__main__":
    main()
