# Nonuniform Robin Diffusion ↔ Effective Schrödinger Operator

Research OS v1.1.0 case study applying Liouville transformation to the user's nonuniform natural-scale Robin diffusion model.

## Files

- \`theory-card-natural-scale.md\` — source diffusion theory and crossing/recrossing results.
- \`theory-card-effective-schrodinger.md\` — transformed Schrödinger operator.
- \`comparison-and-mapping.md\` — exact unitary map, effective potential, boundary map, and modal criterion.
- \`transfer-certificate.md\` — authorized and rejected transfers.
- \`PILOT_REPORT.md\` — source review, derivation, numerical check, and originality assessment.
- \`run-record.md\` — computation provenance.
- \`verify_liouville_robin.py\`, \`input.json\`, \`result.json\` — executable check and native output.

## Main result

For smooth positive speed density \(m(x)\), the natural-scale diffusion operator on \(L^2(m\,dx)\) is unitarily equivalent to a Schrödinger operator with potential

\[
V_m(s(x))=\frac{m''}{4m^2}-\frac{5(m')^2}{16m^3}
\]

and transformed Robin boundary parameters. The user's cosine-profile modal-reversal condition can be rewritten exactly in the effective Schrödinger variables. The original diffusion capture probabilities retain their diffusion interpretation.
