---
name: theoretical-development
description: Develop mathematical and physical theories from a defined research question. Use for model construction, analytic derivation, theorem formulation, mechanism identification, and prediction development.
---

# Theoretical Development

Convert a defined scientific or mathematical question into a precise result. The model and derivation are instruments for answering the question.

## Required starting point

Recover the central question, evidence-backed gap, intended contribution, and predeclared acceptance criteria. Inspect relevant primary literature, project notes, source code, data, and previously validated results. Reuse reliable work rather than restarting it.

## Workflow

1. **State the target result.** Write the desired theorem, identity, mechanism, bound, asymptotic law, or prediction in one precise sentence. Explain which part of the research question it answers.
2. **Establish the baseline.** Define the known equations, established results, limiting cases, and physical or mathematical setting before introducing the new construction.
3. **Identify the new mechanism or construction.** Explain why it is the relevant route from the unresolved question to the target result. Distinguish the proposed mechanism from standard ingredients.
4. **Fix the formal setting.** Define variables, spaces, domains, dimensions, units, boundary/initial conditions, sign conventions, parameter regimes, and regularity assumptions.
5. **Separate assumptions.** Record fundamental assumptions, modelling choices, approximations, and technical hypotheses. State where each enters and which results depend on it.
6. **Build the derivation in dependency order.** Derive only the intermediate identities, equations, lemmas, or amplitudes needed for the central result. For each step, state the mathematical identity, theorem, approximation, or physical principle used.
7. **Formulate the central result.** State the proposition, theorem, mechanism, or prediction with exact hypotheses and conclusion. Keep the proof or derivation separate from interpretation.
8. **Extract the scientific consequence.** Connect the result to an observable, measurable signal, parameter relation, stability criterion, corollary, sharpness statement, example, or asymptotic consequence. For a benchmark application, distinguish its numerical values from the general result.
9. **Plan decisive verification.** Select analytic checks, counterexamples, independent derivations, numerical benchmarks, or physical consistency tests that target named failure modes. Set acceptance criteria before execution.
10. **Route specialized work.** Use proof-verification for rigorous proof and selective Lean formalization; scientific-computing for numerical execution and provenance; physics-validation for physical consistency; comparative-analysis and originality-assessment when prior-work relations affect the claim.

## Required deliverables

- Target statement and contribution type.
- Baseline and new mechanism/construction.
- Definitions, conventions, and assumptions ledger.
- Derivation dependency map and step-by-step derivation.
- Formal theorem/proposition or precise physical claim.
- Observable, mathematical consequence, or benchmark prediction.
- Verification plan, acceptance criteria, and outcomes.
- Closest-prior-result comparison and material open items.

## Quality rules

- The scientific question determines the model; do not select a model and then search for a question to justify it.
- Never hide assumptions inside algebra.
- Preserve quantifiers, domains, parameter restrictions, units, and boundary conditions.
- Distinguish exact identities from approximations and asymptotic statements.
- Distinguish a derivation from an independent verification of that derivation.
- Do not promote a numerical pattern to a theorem without proof.
- Do not infer a physical mechanism from a fit or correlation alone.
- Do not run scans or calculations that do not affect the central result, its interpretation, or a necessary validation.
- State the result at the strongest level actually established.
- Do not weaken a proven result because unrelated project work remains unfinished.
