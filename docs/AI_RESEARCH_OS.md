# AI Research OS

## Purpose

AI Research OS coordinates research discovery, scientific development, and publication through reusable skills. It complements the multi-model orchestration code in this repository: the orchestration layer selects and runs models; the skills layer defines how research work should be performed and verified.

## Distribution

- **Codex:** the eleven canonical Agent Skills live in `.agents/skills/` and are the repository's standard discovery path.
- **ChatGPT web/Work:** the private plugin source lives in `skills/` and exposes four cross-surface workflow skills.
- These are separate deployment targets. The plugin layer complements the canonical Agent Skills and reuses the separately maintained `high-energy-theory-research` specialist skill for substantial high-energy theory tasks.


## Skill architecture

- `research-controller`: task classification, prior-work reuse, routing, acceptance criteria, status tracking, and stopping rules.
- `research-discovery`: source-grounded literature review, conceptual differentiation, theory comparison, and originality assessment.
- `scientific-development`: mathematical and physical derivations, theorem development, code, numerical validation, and reproducibility.
- `publication-workflow`: manuscript architecture, writing, journal matching, submission preparation, and reviewer responses.
- `particle-physics-statistical-inference`: experiment-facing likelihood construction and calibrated inference for particle-physics predictions.

The installed `high-energy-theory-research` skill remains the specialist workflow for substantial high-energy theory tasks. AI Research OS routes to it rather than duplicating its domain-specific procedures. For experiment-facing particle-physics work, `particle-physics-statistical-inference` connects the predicted differential rate to detector response, expected counts, Poisson or extended unbinned likelihoods, nuisance profiling, calibrated likelihood-ratio tests, confidence regions, limits, and expected predictions.

## Research comparison protocol

For comparing papers, theories, models, or theorems, use eight steps:

1. **Concept decomposition:** extract exact objects, definitions, claims, and assumptions.
2. **Unified comparison coordinates:** establish the same comparison axes for each source, including objects, definitions, assumptions, relations, methods, results/observables, interpretation, and evidence.
3. **Common-structure identification:** identify genuinely shared mathematical, logical, mechanistic, or inferential structures.
4. **Key-difference localization:** identify where definitions, domains, assumptions, boundary conditions, mechanisms, proofs, observables, or evidence diverge.
5. **Theory-relation determination:** classify inclusion, generalization, specialization, equivalence, reduction, competition, complementarity, or non-correspondence, with an explicit criterion.
6. **Originality assessment:** determine the exact contribution of each source relative to the closest prior work.
7. **New-question generation:** use the structural differences and unresolved mappings to formulate a small set of concrete, testable research questions or candidate propositions.
8. **Primary-source and result verification:** return to original papers, equations, proofs, code, calculations, and data to verify the comparison and any proposed transfer.

## Project workflow

1. Recover project context and inspect the canonical repository before starting.
2. Search for existing results and reuse those with matching source, inputs, assumptions, and validation.
3. Define the deliverable, acceptance checks, evidence, and stopping condition before execution.
4. Route only to the skills needed for the task.
5. Separate proposed, derived, computed, archived, numerically validated, and physically validated states.
6. Archive substantial work with source revision, input hashes, environment, parameters, native outputs, and validation records.
7. Prepare the manuscript and submission package only after the relevant scientific claims are established.

## Execution and archival policy

Follow [RESEARCH_COMPUTE_POLICY.md](../RESEARCH_COMPUTE_POLICY.md). Primary computation runs in the actual active execution environment; GitHub is the canonical archive; GitHub Actions is used for CI and independent verification, not as a silent replacement for primary computation.

Preserve three artifact layers:

- Scientific Data: original inputs, native outputs, tables, and provenance.
- Plotting Source: plotting scripts, style configuration, and figure-generation inputs.
- Presentation: generated PDF, PNG, SVG, and manuscript figures.

## Acceptance gates

- G1 - Research basis: the question, closest prior work, and contribution target are clear.
- G2 - Scientific result: the central derivation, theorem, mechanism, or quantitative result is established.
- G3 - Validation: the predefined numerical and independent physical checks pass.
- G4 - Manuscript: claims, equations, figures, citations, and writing pass the fixed audit.
- G5 - Submission: journal scope, article type, formatting, anonymization, and declarations are verified.

Set the checks before execution. Close a stage when its criteria pass. Reopen it only for a concrete error, new evidence, or material change.

## Communication standard

Use direct, evidence-led research communication. Prefer conclusion, evidence, results, and only the remaining work that affects the next stage. Avoid defensive writing, repetitive caveats, generic disclaimers, and unrelated future-work lists.
