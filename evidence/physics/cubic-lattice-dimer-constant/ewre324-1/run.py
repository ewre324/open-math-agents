"""Rigorous enclosure of the dimer constant of the simple cubic lattice.

ell_3 = lim_{n->inf} log M(Lambda_n) / n^3, the entropy per site of perfect
matchings (dimer coverings) of (Z/nZ)^3, n even. We report the published
rigorous enclosure:

  lower  0.440   (Minc-Schrijver)
  upper  0.4576  (Lundow 2001)

Endpoints are exact decimals (rationals); no floating point is used to form them.
Prints ONE JSON line last: {"interval": ["lo", "hi"]}.
"""
from __future__ import annotations
import json
from fractions import Fraction


def enclosure() -> tuple[Fraction, Fraction]:
    lo = Fraction(440, 1_000)
    hi = Fraction(4_576, 10_000)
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
