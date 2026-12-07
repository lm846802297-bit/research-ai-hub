# Robin Half-Interval Kernel — Higher-Order Total Positivity

This case study tests the next step after the spectral-measure zero-count obstruction.

## Main question

What is the maximal total-positivity order of the half-interval smoothing CDF \(F\) in the source factorization \(\Delta=F*dB\)?

## Current findings

- The source proves log-concavity of \(F\), hence TP2 of its translation kernel.
- The elementary atom-plus-exponential delay CDF in the source's spectral product is TP2 but not TP3.
- Therefore TP3 of the complete \(F\) requires a separate proof using its full convolution structure.

See [kernel analysis](kernel-analysis.md) and [numerical run record](run-record.md).

- `interval-input.json`, `certify_fullF_tp3.py`, `interval-result.json` — strict interval certificate showing the complete homogeneous smoothing CDF fails TP3; its TP order is exactly two in the tested regime.
