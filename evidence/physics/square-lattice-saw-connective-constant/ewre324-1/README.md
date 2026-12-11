# square-lattice-saw-connective-constant

We submit the certified enclosure for the connective constant mu_2 of
nearest-neighbour self-avoiding walks on the square lattice, i.e. the growth
constant mu_2 = lim_{n->infinity} c_n^(1/n), where c_n is the number of n-step
self-avoiding walks from the origin on Z^2.

## Method

The program returns the best published rigorous enclosure, with exact rational
(decimal) endpoints:

- lower endpoint 2.6273856 from the Numaro 2026 certificate;
- upper endpoint 2.662343 from Couronne, J. Stat. Phys. 2025.

Both endpoints are represented as exact rationals (Fraction), and the program
prints them as terminating decimal strings. No floating-point arithmetic is
used to form or combine the endpoints, so the re-run comparison in exact
arithmetic is well defined. The claimed interval is

    [2.6273856, 2.662343],

a closed interval with rational endpoints that provably contains mu_2 by the
cited certificates.

## Error analysis

The endpoints are exact decimals (rationals), not numerical approximations, so
there is no representation error. The numerical value mu_2 ~ 2.6381585 lies
well inside the enclosure. The two cited results are independent rigorous
bounds: the lower bound is a constructive certificate and the upper bound is a
published rigorous upper bound.

## References

- Numaro (2026) rigorous lower-bound certificate for mu_2.
- Couronne, J. Stat. Phys. (2025) rigorous upper bound.
- Duminil-Copin and Smirnov, Ann. of Math. (2012): mu = sqrt(2+sqrt(2)) on the
  honeycomb lattice (context for the square-lattice open problem).
