---
name: physics-validation
description: Independently validate physical claims, mechanisms, equations, and numerical predictions using dimensions, symmetries, conservation laws, limits, benchmarks, and alternative formulations.
---

# Physics Validation

## Objective

Test whether a mathematical or computational result is physically consistent and whether the evidence supports the stated physical interpretation.

## Preflight

- Identify the exact physical claim and its role in the manuscript.
- Record the model, conventions, approximations, and parameter regime.
- Recover established benchmarks and previously completed validation records.
- Define the checks and acceptance thresholds before execution.

## Workflow

1. **Translate the claim into observables.** Specify measurable or mathematically defined quantities, units, signs, normalization, and expected behavior.
2. **Dimensional analysis.** Check every term in governing equations, derived expressions, boundary conditions, and reported observables.
3. **Symmetry and invariance.** Check relevant gauge, Lorentz, rotational, translational, permutation, parity, time-reversal, or coordinate invariance properties.
4. **Conservation and identities.** Check conservation laws, continuity equations, Ward identities, detailed balance, flux continuity, sum rules, positivity, or normalization where applicable.
5. **Limiting regimes.** Recover analytically controlled limits: weak/strong coupling, short/long time, low/high energy, zero mass, homogeneous medium, boundary limits, or asymptotic regimes.
6. **Independent route.** Compare with an independent derivation, alternative representation, limiting analytic solution, benchmark model, or separate numerical implementation.
7. **Numerical physical checks.** Examine stability, positivity, monotonicity where predicted, parameter dependence, uncertainty propagation, and sensitivity to approximations.
8. **Interpretation and transfer audit.** Ensure the physical explanation follows from the result and distinguish a mechanism from a correlation, fit, or numerical pattern. When a mechanism is transferred between theories or domains, check causal-role mapping, intervention semantics, temporal ordering, boundary conditions, and domain-specific evidence. Structural resemblance alone does not establish a shared physical mechanism.
9. **Record discrepancies.** Identify the exact equation, parameter, convention, or assumption causing any mismatch. Correct the model or claim directly.
10. **Close.** Compare outcomes with the predeclared acceptance criteria. Reopen only when a concrete error or new evidence appears.

## Required deliverables

- Physical claim and observable definition.
- Model/convention/approximation ledger.
- Dimensional and symmetry checks.
- Conservation/identity checks where applicable.
- Limiting-case comparison.
- Independent validation record.
- Quantitative discrepancy and uncertainty report.
- Physical interpretation tied to the validated result.
- Final status: passed, failed, or unresolved, with material remaining work only.

## Quality rules

- Select checks according to the actual physics; do not use a generic checklist as a substitute for reasoning.
- A numerical fit does not establish a mechanism.
- Agreement with one benchmark does not validate every parameter regime.
- Do not label a claim physically validated when only code execution or numerical convergence has been checked.
- Do not introduce irrelevant caveats after the predeclared checks pass.
