# Numerical Run Record — Homogeneous Robin Spectral Coefficient Signs

## Run identity

- Run ID: \`ROBIN-SPECTRAL-SIGN-001\`
- Question: Does the raw spectral coefficient sequence exhibit sign oscillation in the homogeneous Robin case?
- Model: \(m(x)=1\) on \((0,1)\).
- Robin parameters: \(a=1\), \(b=2\).
- Release point: \(y=0.37\).
- Modes: first 200 positive eigenvalues.
- Execution: ChatGPT Linux container.
- Date: 2026-12-08.

## Exact files and hashes

| File | SHA-256 |
|---|---|
| \`input.json\` | \`b9bb6926da2e47adbb2f8cbf45548c86c8adc20d379f61ff1fb69c990babfdc7\` |
| \`verify_homogeneous_signs.py\` | \`777331cfc3995a3a403ea220b20b1b8c9f458fc0bc9e9bc3ce03d7d4c7f307f8\` |
| \`result.json\` | \`ceed67568473b4ea5c8468a8460f1d5d6a48257bf97edfd50e4a6703cf700852\` |

## Method

For \(m=1\), the positive eigenvalues are \(\lambda_n=k_n^2\), where \(k_n\) solves

\[
(a+b)\cos k+\left(\frac{ab}{k}-k\right)\sin k=0.
\]

An eigenfunction with positive value at the left endpoint is proportional to

\[
\varphi_n(x)=\cos(k_nx)+\frac{a}{k_n}\sin(k_nx).
\]

The sign of the capture coefficient \(\beta_n(y)\) is the sign of

\[
\varphi_n(y)[b\varphi_n(1)-a\varphi_n(0)],
\]

because the normalization and \(\lambda_n\) are positive. Roots were found with SciPy's Brent method in disjoint intervals around \(n\pi\).

## Results

- 200 nonzero modal coefficients.
- 125 sign changes in the computed sequence.
- First 30 signs: \`--+--++-++-++--+--+--++-++-++-\`.
- Last 30 signs: \`++-++-++--+--+--++-++-++--+--+\`.
- Maximum \(|k_n-n\pi|\) over the last 50 roots: \(6.3239250695801275\times10^{-3}\).

## Environment

- OS: Linux x86_64, glibc 2.41.
- Python: 3.13.5.
- NumPy: 2.3.5.
- SciPy: 1.17.0.
- CPU: 5 visible logical CPUs.
- GPU: not used.

## Interpretation

This finite numerical witness supports the oscillatory high-mode sign pattern predicted by the asymptotic calculation. It does not, by itself, prove infinitely many sign changes. The analytic asymptotic argument is recorded in \`spectral-measure.md\`.

The computation does show that the raw coefficient variation is already large in a homogeneous model whose cumulative capture difference has a one-crossing theorem. Thus a direct coefficient-variation bound is not a useful sharp classification in this case.
