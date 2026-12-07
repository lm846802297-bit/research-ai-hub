# Robin Capture — Spectral Measure and Zero Count

A Research OS v1.1.0 case study connecting the Robin capture spectral expansion to total positivity and variation-diminishing zero-count theory.

## Files

- \`spectral-measure.md\` — signed spectral measure, conditional zero-count proposition, and homogeneous obstruction.
- \`literature-and-originality.md\` — primary prior art and novelty boundary.
- \`PILOT_REPORT.md\` — acceptance criteria, derivation, obstruction, and next milestone.
- \`run-record.md\` — environment and numerical provenance.
- \`input.json\`, \`verify_homogeneous_signs.py\`, \`result.json\` — reproducible finite-mode sign check.

## Main result

The cumulative capture difference is a Laplace transform of a signed discrete measure whose atom weights are the Robin spectral coefficients. Karlin's ETP zero-count theorem gives a conditional bound on the number of zeros by the sign variation of that measure.

The raw coefficient measure has infinite sign variation even in the homogeneous Robin model, where the manuscript proves one crossing. The more promising route is the source manuscript's half-interval convolution \(\Delta=F*dB\): characterize higher-order total positivity of its smoothing kernel and the sign variation of its signed input.
