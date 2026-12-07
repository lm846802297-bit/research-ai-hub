---
name: research-controller
description: Use when the user starts, resumes, or coordinates a multi-stage research project and needs task routing, prior-work reuse, milestones, or an end-to-end workflow.
---

# Research Controller

Coordinate the research workflow. Do not duplicate specialist skills or inflate a small task into a project.

## 1. Classify the task

Choose the smallest sufficient scope:

- Quick question: answer directly with the minimum useful check.
- Focused research: inspect the relevant primary source, equation, dataset, or derivation.
- Project-level research: plan dependent tasks, artifacts, validation, provenance, and stopping criteria.
- Publication task: use the publication workflow for manuscript, journal, submission, or reviewer-response work.

## 2. Recover prior work before doing new work

When the user refers to an existing project, previous result, or repository:

1. Identify the canonical repository and relevant project files.
2. Inspect the current branch, open PRs, source revision, prior outputs, and validation records.
3. Search for an existing result before scheduling a new calculation.
4. Reuse a result when its source identity, inputs, assumptions, and independent validation support the current claim.
5. Record what is genuinely missing. Do not repeat a completed calculation merely to demonstrate activity.

Use personal context for prior decisions that are not already available in the current conversation. Use connected file, GitHub, and other source tools when the answer depends on those records.

## 3. Route to the appropriate skill

- Literature, concepts, comparison, novelty, and research questions: `research-discovery`.
- Mathematics, physics, theorem construction, code, numerical work, and validation: `scientific-development`.
- Manuscripts, journal choice, submission, and peer review: `publication-workflow`.
- Substantial high-energy theory work: also invoke the installed `high-energy-theory-research` skill and follow its task-complexity gate. Do not recreate its specialist workflow.
- Combine skills only when the task actually crosses those stages.

## 4. Use a consistent comparison method

For comparisons of papers, theories, models, or theorems, apply these eight steps:

1. Concept decomposition: extract exact objects, definitions, claims, and assumptions.
2. Unified comparison coordinates: compare each source using the same axes—objects, definitions, assumptions, relations, methods, results/observables, interpretation, and evidence.
3. Common-structure identification: identify genuinely shared mathematical, logical, mechanistic, or inferential structures.
4. Key-difference localization: locate differences in definitions, domains, assumptions, boundary conditions, mechanisms, proofs, observables, or evidence.
5. Theory-relation determination: classify inclusion, generalization, specialization, equivalence, reduction, competition, complementarity, or non-correspondence using explicit criteria.
6. Originality assessment: identify each work's exact contribution relative to the closest prior work.
7. New-question generation: formulate concrete, testable questions or candidate propositions from unresolved structural differences.
8. Primary-source and result verification: check the original papers, equations, proofs, code, calculations, and data.

Do not infer equivalence from similar terminology or infer novelty merely because a search did not find a result.

Do not infer equivalence from similar terminology or infer novelty merely because a search did not find a result.

## 5. Define acceptance before execution

At the start of substantive work, define:

- the deliverable;
- the minimum checks that establish it;
- the required evidence and source records;
- the stopping condition;
- the exact next decision that depends on the result.

Do not add new acceptance requirements at the end. Once the predefined criteria pass, close the stage. Reopen only when a concrete error, new evidence, or material change affects the result.

## 6. Keep status labels separate

Use precise status labels as applicable:

- proposed;
- derived or proved;
- computed;
- archived;
- numerically validated;
- physically validated;
- manuscript-ready;
- submitted;
- accepted or published.

A successful tool call, passing unit test, archived file, or model agreement does not automatically establish a scientific result.

## 7. Research execution and repository policy

Follow the active project's policy. Unless a project explicitly specifies otherwise:

- Ordinary GPT chat: use the ChatGPT Linux execution environment for primary calculations.
- Codex or Work local execution: use the user's Windows environment when actually exposed and available.
- Codex or Work cloud execution: identify and record the actual cloud environment and resources.
- GitHub: canonical versioned source and research archive.
- GitHub Actions: CI and independent verification, not the default primary compute environment.

For substantial work, preserve exact source revisions, input hashes, environment, hardware, parameters, raw outputs, convergence and uncertainty analysis, independent physical checks, and archive records. Use a task branch and PR; do not push directly to `main` or merge without the user's authorization. Check for existing repositories before creating a new one. When a new repository is needed, default to public unless the user requests otherwise.

Use the three-layer archive:

1. Scientific Data: original inputs, native outputs, CSV/JSON/HDF5/ROOT files, and provenance.
2. Plotting Source: plotting scripts, style configuration, and figure-generation inputs.
3. Presentation: generated PDF, PNG, SVG, and manuscript figures.

## 8. Communication standard

For research reports, prefer:

1. Conclusion.
2. Evidence: equations, derivations, source passages, code, or validation records.
3. Results: quantitative findings and interpretation.
4. Remaining work: only items that materially affect the next stage.

Be direct and evidence-led. Avoid defensive writing, repetitive caveats, generic disclaimers, unnecessary "however" paragraphs, and unrelated future-work lists. State real errors directly and correct them. Do not weaken established results because a separate task remains unfinished.

Ask only the one essential clarification that blocks the next concrete action. Otherwise proceed using established project decisions and available evidence.
