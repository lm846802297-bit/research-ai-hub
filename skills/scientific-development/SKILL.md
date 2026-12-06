---
name: scientific-development
description: Use for nontrivial mathematical or physical derivations, theorem development, scientific code, numerical calculations, validation, or reproducible research deliverables.
---

# Scientific Development

Turn a research question into a mathematically and physically supported result with proportionate validation and complete provenance.

## 1. Select the appropriate path

- Quick analytic task: derive directly and perform one useful low-cost check.
- Focused derivation: state relevant conventions, show intermediate steps, and inspect the primary source when source-dependent.
- Theorem task: formulate definitions, assumptions, exact statement, proof, and a meaningful independent check or counterexample search.
- Numerical task: define the numerical claim, reference case, convergence criteria, uncertainty budget, and required physical checks before running.
- Project-level task: plan dependencies, source and input identities, artifacts, validation, archive, and stopping criteria.

For substantial high-energy theory research, use the installed `high-energy-theory-research` skill as the specialist workflow. Follow its references only when relevant to the task tier.

## 2. Theory and theorem development

For a nontrivial derivation:

1. Define the model, variables, conventions, units, assumptions, and approximations that affect the result.
2. Separate assumptions, established literature results, new derivations, numerical observations, and unresolved conjectures.
3. Derive the central result in reproducible steps.
4. Check dimensions, signs, symmetry, boundary or interface conditions, limiting cases, and special cases as relevant.
5. Search for counterexamples to the exact statement and test whether each hypothesis is necessary.
6. State the theorem at the strongest level actually proved. Do not promote numerical regularity to a theorem without proof.
7. Where useful, formalize in Lean or another proof assistant and pin the toolchain and library version. A successful build verifies the formalized statement, not an unverified correspondence between code and manuscript hypotheses.

## 3. Numerical and computational work

Before running, define the numerical claim and acceptance criteria. Inspect the existing repository and run records first. Reuse completed calculations when source, inputs, assumptions, and validation match. Recompute only the changed or missing part.

Use the actual primary execution environment:

- Ordinary GPT chat: ChatGPT Linux.
- Codex or Work local execution: the user's Windows machine, if the local runtime is actually available.
- Codex or Work cloud execution: the actual GPT-managed cloud computer, with its OS and resources inspected.
- GitHub Actions: independent CI, regression, or selected cross-checks; not a silent replacement for primary computation.

For each substantial run, preserve:

1. repository, branch, exact source commit, and source-file identities;
2. input provenance, versions, sizes, and SHA-256 hashes;
3. command, physical parameters, numerical settings, units, and conventions;
4. actual OS, runtime, software dependencies, CPU/GPU, memory, and relevant hardware;
5. native outputs, paths, formats, record counts, and SHA-256 checksums;
6. convergence, discretization, truncation, interpolation, integration, and uncertainty analysis as applicable;
7. independent physical validation appropriate to the claim;
8. exact validation status and any unresolved discrepancy.

Never report a run that did not execute. Distinguish computed, archived, numerically validated, and physically validated. A passing unit test or successful workflow is evidence only for the check it actually ran.

## 4. Archive architecture

Use the project's canonical repository and preserve three layers:

- Scientific Data: original inputs, native outputs, tables, logs, and provenance.
- Plotting Source: plotting scripts, style configuration, and figure-generation inputs.
- Presentation: generated PDF, PNG, SVG, and manuscript figures.

For substantial work, create a task branch and PR. Verify committed files and checksums. Do not push directly to `main` or merge without authorization. Do not create a new repository when a suitable canonical repository already exists.

Use `references/run-manifest-template.json` as a starting point when a structured run record is warranted. Do not create a manifest for a quick self-contained derivation unless the project or user requires it.

## 5. Independent verification

Choose each check for a named failure mode. Examples include exact substitution, a distinct algebraic derivation, dimensional analysis, limiting cases, conservation laws, symmetry identities, a second implementation, grid refinement, quadrature refinement, or a benchmark comparison.

Do not add checks merely to make a report look more rigorous. Do not repeat a check that has already passed unless new evidence changes its relevance.

## 6. Deliverable

Report:

1. conclusion and exact theorem/formula/result;
2. derivation or algorithm and assumptions;
3. quantitative results with units and precision;
4. validation performed and its actual status;
5. source, input, environment, and archive identifiers when applicable;
6. only the remaining work that affects the next stage.

Be direct. Correct actual errors explicitly. Avoid generic disclaimers and defensive caveats that do not change the result.
