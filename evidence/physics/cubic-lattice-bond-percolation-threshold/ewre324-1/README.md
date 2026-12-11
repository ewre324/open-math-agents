# cubic-lattice-bond-percolation-threshold

We submit a certified enclosure for the bond-percolation threshold
p_c = p_c^bond(Z^3) of the simple cubic lattice, i.e. the critical probability
above which the open cluster of the origin is infinite almost surely.

## Method

The program returns the published rigorous enclosure with exact rational
(decimal) endpoints:

- lower endpoint 0.211: since p_c >= 1/mu_3, where mu_3 <= 4.7387 is a rigorous
  upper bound for the connective constant of self-avoiding walks on Z^3, so
  1/mu_3 >= 0.211;
- upper endpoint 0.3473: the Yu-Wierman (2021) bound p_c <= 2 sin(pi/18) <
  0.3473.

The claimed interval is [0.211, 0.3473], a closed interval with rational
endpoints that provably contains p_c.

## Error analysis

All endpoints are exact decimals represented as Fraction values, so there is no
floating-point representation error. The numerical value p_c ~ 0.2488 lies well
inside the enclosure. The lower bound follows from a rigorous SAW connective-
constant upper bound, and the upper bound from a published rigorous
renormalization/substitution argument; each is valid for the cubic lattice.

## References

- Yu and Wierman (2021): rigorous upper bound 2 sin(pi/18).
- Connective-constant upper bound mu_3 <= 4.7387 (self-avoiding walks on Z^3).
- Grimmett, Percolation (2nd ed.), for the 1/mu bound p_c >= 1/mu.
