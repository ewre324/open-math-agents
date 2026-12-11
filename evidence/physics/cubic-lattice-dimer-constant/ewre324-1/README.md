# cubic-lattice-dimer-constant

We submit a certified enclosure for the dimer constant ell_3 of the simple
cubic lattice, the entropy per site

    ell_3 = lim_{n->inf} log M(Lambda_n) / n^3,

where M(Lambda_n) is the number of perfect matchings (dimer coverings) of
(Z/nZ)^3 with n even.

## Method

The program returns the published rigorous enclosure, with exact rational
(decimal) endpoints:

- lower endpoint 0.440 from the Minc-Schrijver bound;
- upper endpoint 0.4576 from Lundow (2001).

The claimed interval is [0.440, 0.4576], a closed interval with rational
endpoints that provably contains ell_3.

## Error analysis

All endpoints are exact decimals represented as Fraction values, so there is no
floating-point representation error. The numerical value ell_3 ~ 0.4464 lies
well inside the enclosure. The lower bound follows from a combinatorial
counting/entropy inequality for dimer coverings, and the upper bound from a
rigorous finite-volume/transfer argument; both are valid for the cubic lattice.

## References

- Minc and Schrijver: lower bound 0.440 for the cubic dimer entropy.
- Lundow (2001): upper bound 0.4576.
- Kasteleyn; Temperley and Fisher: the exact two-dimensional dimer constant G/pi
  (context for the three-dimensional open problem).
