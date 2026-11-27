# Cyclic multinomial dispersion: exact profiles and counterexamples

Haobo Ma — ChronoAI Pte Ltd, Singapore  
Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore

Revision 3, 26 November 2026. License: CC BY 4.0 (`cc-by-4.0`).

## Results

For uniform multinomial counts in `n >= 3` cyclic bins and `N >= 1` draws,
write `D = sum_i |X_(i+1)-X_i|` and `v(n,N) = Var(D)/N`.

- The least draw count with a bin-count reversal is two:
  `v(3,2)=4/9 < 1/2=v(4,2)`.
- The first possible decreasing sample-size step starts at three:
  `v(3,4)=644/729 < 32/27=v(3,3)`; the steps from one to two and
  two to three increase for every admissible bin count.
- Exact two-, three- and four-draw formulas identify unique maxima at
  four, three and four bins, respectively.
- For every fixed `N >= 2`, the exact variance per draw is a polynomial
  in `1/n` for `n >= 4`, of degree at most `2N-2`, with first terms
  `4(N-1)/n - 4(N-1)(3N-4)/n^2`. It is eventually strictly decreasing
  as bin count grows. The threshold may depend on `N`.

The source questions are Banić and Elezović, *Discrete total variation
under the multinomial, Part 5: cyclic total variation*,
arXiv:2611.14735v1, Remarks 3.12–3.13, page 15; released 10 November 2026:
https://arxiv.org/abs/2611.14735v1.

The small-sample variance formulas can also be obtained from the same
authors' Part 2, arXiv:2610.17046v1, §3.1, Eq. (3.2) and Lemma 3.6:
https://arxiv.org/abs/2610.17046v1. The note gives direct occupancy proofs
and identifies the first strict failures and the fixed-sample decay law.

## Rebuild

Build the self-contained manuscript with Tectonic 0.17.0:

```sh
tectonic note.tex
python3 verify.py > verification-output.json
```

Alternatively run `pdflatex note.tex` twice. No bibliography database,
figures, Python packages or network access is needed by the checker.
The TeX distribution needs its usual packages and fonts.
The source manifest records member sizes and SHA-256 values.

## Mathematical coverage

The manuscript gives complete written proofs of all four theorems.
The finite checker independently compares weighted count-vector sums
with ordered draw histories, verifies the moment and derivative
identities, and checks the general local formula over the ranges
reported in its JSON output. Infinite-domain conclusions follow from
the written polynomial and occupancy arguments.

The pinned Lean declaration
`D5.S3.TotalVariation.BanicR312Settlement.result` negates the conjunction
of the two global inequalities through the bin-count comparison at four
draws. Its source is:
https://github.com/the-omega-institute/trureturing/blob/b40e9bda5e0bbf3faa1874047f612e763c63a2b7/D5/S3/TotalVariation/BanicR312Settlement.lean.
The smaller counterexamples, sample-size reversals, all-bin profiles,
equality cases and fixed-sample decay law have the written proofs in
the manuscript.

The checker covers:

- Weighted compositions for `N=4, 3<=n<=18` and `(n,N)=(4,5)`;
  independent ordered histories for `N=4, 3<=n<=10` and `(4,5)`.
- Two- and three-draw formulas, together with the one-draw boundary,
  for `3<=n<=30`; independent ordered histories for `3<=n<=10`.
- The general local polynomial versus weighted compositions for
  `2<=N<=8, 4<=n<=8`, and the degree bound and first two coefficients
  for `2<=N<=12`.
- Exact rational moment and derivative identities, strict reversal
  gaps, and the low-draw comparison polynomials.
