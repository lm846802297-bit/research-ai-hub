---
name: scientific-development
description: Use for nontrivial mathematical or physical derivations, theorem development, scientific code, numerical calculations, validation, or reproducible research deliverables.
---

# Scientific Development

Turn a defined scientific or mathematical question into a supported result. The model, derivation, code, and calculation are means to answer the question.

## 1. Select the appropriate path
- Quick analytic task: derive directly and perform one useful low-cost check.
- Focused derivation: state conventions, show necessary steps, and inspect primary sources when needed.
- Theorem task: formulate definitions, assumptions, exact statement, proof, and an independent check or counterexample search.
- Numerical task: define the observable, reference case, convergence criteria, uncertainty budget, and physical checks before running.
- Project-level task: state the unresolved question, exact gap, intended result, dependencies, acceptance criteria, and stopping condition.

For substantial high-energy theory, use the installed high-energy-theory-research specialist workflow.

## 2. Theory and theorem development
1. State the target theorem, identity, mechanism, bound, asymptotic law, or prediction and which part of the question it answers.
2. Establish the baseline equations, known results, and limiting cases.
3. Identify the new mechanism or construction.
4. Define variables, spaces, domains, units, conventions, assumptions, parameter regimes, and boundary/initial conditions.
5. Separate fundamental assumptions, modelling choices, approximations, and technical hypotheses.
6. Derive only the intermediate relations needed for the central result.
7. State the result with exact hypotheses and conclusion; keep proof separate from interpretation.
8. Connect it to an observable, corollary, stability criterion, sharpness statement, example, or quantitative prediction.
9. Define decisive checks and acceptance criteria before execution.

## 3. Numerical and computational work
Inspect the repository and prior runs first. Reuse completed calculations when source, inputs, assumptions, and validation match. Preserve source commit, input hashes, command, parameters, environment/hardware, native outputs, convergence/error analysis, and independent validation. Use the actual primary execution environment; GitHub Actions is for independent verification and CI, not default primary computation.

## 4. Archive architecture
Keep three layers separate: Scientific Data (inputs, native outputs, logs, provenance); Plotting Source (scripts and styles); Presentation (PDF, PNG, SVG, manuscript figures). Use task branches and PRs for substantial work.

## 5. Verification
Choose checks for named failure modes: independent derivation, dimensions, limiting cases, conservation, symmetry, positivity, counterexamples, second implementation, grid/quadrature refinement, or benchmarks. Do not repeat passed checks without new evidence.

## 6. Deliverable
Report the exact result, derivation and assumptions, quantitative output, validation status, provenance, and only material remaining work.

## Quality rules
The scientific question determines the model. Never hide assumptions. Distinguish exact identities, approximations, computed observations, and conjectures. Do not promote numerical patterns to theorems or fits to mechanisms. Avoid scans that do not affect the central result or its validation. State proven results directly.
