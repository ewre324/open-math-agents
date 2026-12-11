# square-lattice-site-percolation-threshold

We submit a certified enclosure for the site-percolation threshold
p_c = p_c^site(Z^2) of the square lattice, i.e. the critical density above
which the open cluster of the origin is infinite almost surely.

## Method

The program returns the best published refereed rigorous enclosure, with exact
rational (decimal) endpoints:

- lower endpoint 0.556 from van den Berg and Ermakov (1996);
- upper endpoint 0.666894 from Oberly and Wierman (2024).

The claimed interval is [0.556, 0.666894], a closed interval with rational
endpoints that provably contains p_c.

## Error analysis

All endpoints are exact decimals represented as Fraction values, so there is no
floating-point representation error. The numerical value p_c ~ 0.5927 lies well
inside the enclosure. Each endpoint is a published rigorous bound for site
percolation on Z^2: the lower bound uses a comparison/finite-box argument and the
upper bound a renormalization/substitution argument, so the cited endpoints are
valid for the square lattice.

## References

- van den Berg and Ermakov (1996): rigorous lower bound 0.556.
- Oberly and Wierman (2024): rigorous upper bound 0.666894.
- Grimmett, Percolation (2nd ed.), for background on site percolation.
