---
name: scientific-computing
description: Design, execute, validate, and archive reproducible scientific computations. Use for numerical simulations, parameter scans, symbolic-numeric workflows, data processing, and computational evidence supporting research claims.
---

# Scientific Computing

## Objective

Produce scientifically interpretable computational results with exact provenance, numerical error control, independent checks, and durable project archival.

## Mandatory preflight

1. Identify the owning research repository and inspect its current branches, source, data, prior runs, issues, and pull requests.
2. Search for existing results, source fingerprints, input hashes, and independent validation records. Reuse reliable completed results; compute only missing or specifically challenged quantities.
3. Read the repository's AGENTS.md and compute policy. Follow the actual execution environment selected by the active mode.
4. State the scientific quantity, units, governing equations, numerical method, and acceptance criteria before running.
5. If required data, dependencies, or compute resources are unavailable, record the exact blocker. Never silently substitute a different execution environment.

## Workflow

1. **Define the run.** Record the scientific question, target observable, expected output, and acceptance criteria.
2. **Freeze inputs.** Identify exact source commit and input files/versions. Compute SHA-256 hashes for source inputs and data. Record external data URLs, access dates, and versions.
3. **Record the environment.** Capture execution mode and machine identity; OS/image; CPU and GPU model and actual usage; RAM and storage; runtime/compiler; Python and package versions; numerical libraries; and relevant hardware settings.
4. **Specify the method.** Record equations, discretization, grids, quadrature, tolerances, precision, solver, initial/boundary conditions, parameter values, units, random seeds, and command line.
5. **Execute in the selected primary environment.** Preserve stdout/stderr, logs, checkpoints, and native outputs. Distinguish a planned run from a run that actually executed.
6. **Analyze numerical error.** Perform resolution/order refinement, tolerance variation, truncation and interpolation checks, conditioning/stability analysis, and uncertainty propagation as appropriate to the observable.
7. **Validate independently.** Use analytic limits, dimensional checks, conservation laws, known benchmarks, an independent implementation, alternative quadrature/solver, or physical identities selected for the actual claim.
8. **Compare with existing results.** Explain agreement or discrepancy using matched conventions, assumptions, parameters, and precision. Do not tune a result merely to force agreement.
9. **Archive.** Commit source, input provenance, run manifest, native outputs, plots, logs/checkpoints needed for reproduction, SHA-256 manifest, and validation report to the owning repository on a task branch and open a PR.
10. **Verify archival integrity.** Retrieve the committed files and verify paths, sizes, record counts, and hashes. Keep archive status separate from scientific validation status.

## Required run record

Every substantial run must preserve:
- repository, branch, exact source commit, and source-file identities;
- input provenance, versions, sizes, and SHA-256 hashes;
- exact command and all physical/numerical parameters;
- actual OS, hardware, runtime, and dependency versions;
- output paths, formats, counts, units, and SHA-256 hashes;
- convergence/error analysis and tolerances;
- independent validation method and results;
- logs, exit status, and archival commit/PR.

## Status vocabulary

Report these independently:
- **Computed:** the program actually ran and produced the stated output.
- **Archived:** the exact result and provenance are stored in the owning repository.
- **Numerically validated:** the declared numerical error and convergence checks passed.
- **Physically validated:** independent physical identities, limits, or checks appropriate to the claim passed.

A result may have some statuses and not others. Never infer one status from another.

## Execution policy

- Ordinary GPT chat: use the ChatGPT Linux execution environment for primary computation.
- Codex/Work: use the actual Windows local environment or assigned GPT-managed cloud computer, and record which one ran the code.
- GitHub Actions: reserve for independent verification, regression tests, and CI; do not use it as the default primary compute environment.
- If execution requires a specialized backend, explicitly name it and record full provenance. Do not describe remote execution as local execution.

## Quality rules

- Do not rerun reliable completed work without a concrete reason.
- Do not overwrite native results; create versioned runs.
- Do not treat a successful script exit as scientific validation.
- Do not claim hardware acceleration unless the hardware was exposed and actually used.
- Do not archive only figures when native data are needed to support the claim.
- Do not leave the only copy in a temporary session or expiring artifact.
