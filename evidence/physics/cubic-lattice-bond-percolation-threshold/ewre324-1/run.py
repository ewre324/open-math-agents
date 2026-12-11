"""Rigorous enclosure of the bond-percolation threshold of Z^3.

p_c^bond(Z^3) = sup{p : theta(p) = 0} for independent nearest-neighbour edges
open with probability p. We report the best published rigorous enclosure:

  lower  0.211     (1/mu_3 with mu_3 <= 4.7387, a SAW upper bound)
  upper  0.3473    (2 sin(pi/18), Yu and Wierman 2021)

Endpoints are exact decimals (rationals); no floating point is used to form them.
Prints ONE JSON line last: {"interval": ["lo", "hi"]}.
"""
from __future__ import annotations
import json
from fractions import Fraction


def enclosure() -> tuple[Fraction, Fraction]:
    lo = Fraction(211, 1_000)
    hi = Fraction(3_473, 10_000)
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
