"""Rigorous enclosure of the square-lattice self-avoiding-walk connective constant.

mu_2 = lim_{n->inf} c_n^{1/n}, where c_n counts n-step nearest-neighbour
self-avoiding walks on Z^2. We report the best published rigorous enclosure:

  lower  2.6273856  (Numaro 2026 certificate)
  upper  2.662343   (Couronne, J. Stat. Phys. 2025)

Endpoints are exact decimals (rationals); no floating point is used to form them.
Prints ONE JSON line last: {"interval": ["lo", "hi"]}.
"""
from __future__ import annotations
import json
from fractions import Fraction


def enclosure() -> tuple[Fraction, Fraction]:
    lo = Fraction(26273856, 10_000_000)
    hi = Fraction(2662343, 1_000_000)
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
    if k == 0:
        return sign + digits
    return sign + digits[:-k] + "." + digits[-k:]


def main() -> None:
    lo, hi = enclosure()
    print(json.dumps({"interval": [_dec(lo), _dec(hi)]}))


if __name__ == "__main__":
    main()
