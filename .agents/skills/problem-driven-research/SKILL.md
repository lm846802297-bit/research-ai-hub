---
name: problem-driven-research
description: Turn an unresolved scientific or mathematical problem into a coherent research plan, verified result, and problem-led manuscript architecture. Use when starting, reshaping, or coordinating a substantial research project.
---

# Problem-Driven Research

## Objective

Build research as a connected argument from an unresolved question to a precise contribution and its verification. The research question determines the model, method, calculations, validation, and paper structure.

A paper is an argument that answers a scientific question, not a chronological record of activities or a collection of calculations.

## Core research chain

Use this logical chain, adapting it to the discipline:

**Unresolved problem → precise gap → proposed mechanism or method → formal setup → derivation or analysis → central result → observable or mathematical consequence → quantitative and independent verification.**

The chain defines dependencies, not mandatory section headings. Do not force a stage that has no role in the research.

## Workflow

### 1. State the problem

Write the central research question in one or two precise sentences.

Identify:
- the object, phenomenon, theorem, dataset, or system being studied;
- what is currently unknown or unresolved;
- why resolving it matters scientifically;
- the quantity, proposition, or explanation that would answer it.

A broad topic is not yet a research question. Convert it into a question that can be answered by a derivation, theorem, mechanism, measurement, computation, or discriminating prediction.

### 2. Establish the baseline and exact gap

Recover the project's existing work, reliable calculations, source code, data, and validation records before starting new work.

Use primary literature to identify:
- the closest established results;
- the assumptions and methods behind them;
- what they already explain;
- the precise step that remains unresolved.

Distinguish a genuine scientific gap from a new parameter choice, a change of notation, a missing citation, or an untested application. Keep the literature review proportional to this gap.

### 3. Choose the contribution strategy

State what new result is intended and how it can answer the question. Examples include:
- a new physical mechanism or model;
- a theorem, identity, bound, or asymptotic law;
- a new analytical method or computational procedure;
- a new relation or a rigorously justified transfer between theories;
- a quantitative prediction or a new interpretation supported by evidence.

Write the proposed logic in a short chain: **question → construction/mechanism → decisive result → consequence**.

Identify the closest prior work and the exact expected difference. Treat an unverified contribution as a candidate, not an established result.

### 4. Fix the formal setting

Before deriving, define the objects, variables, spaces, domains, units, conventions, assumptions, parameter regimes, and relevant boundary or initial conditions.

Separate:
- established facts and imported results;
- model choices and physical assumptions;
- exact identities and approximations;
- hypotheses that still require proof or data.

### 5. Develop the central result

Build the derivation or analysis in dependency order:
1. establish the baseline equations, definitions, or known limiting case;
2. introduce the new mechanism, construction, or method;
3. derive the intermediate relations needed for the target;
4. isolate the decisive theorem, formula, mechanism, or prediction.

For each intermediate calculation, state which part of the central question it resolves. Remove work that does not affect the result, its interpretation, or a necessary verification.

### 6. State the result and its meaning

Formulate the main result precisely, with its hypotheses and domain.

Explain:
- what follows from the derivation;
- which part is new relative to prior work;
- whether the result is general or benchmark-specific;
- what mathematical or physical structure it reveals.

Keep proof or derivation distinct from interpretation. Do not promote a numerical pattern to a theorem or a fit to a mechanism.

### 7. Connect to a system, observable, or consequence

Translate the result into the object that makes it scientifically meaningful.

Depending on the field, this may be:
- an observable, event spectrum, cross section, or experimental signature;
- a parameter relation, phase boundary, stability criterion, or measurable prediction;
- a theorem corollary, sharpness result, counterexample, asymptotic consequence, or explicit example;
- a dataset-level inference or a consequence in a target discipline.

For phenomenology and experiment-facing theory, connect the analytic result to a concrete detector, target, or measurement. For pure mathematics, use mathematical consequences rather than forcing an experimental application.

### 8. Verify the claims that carry the argument

Before execution, define the decisive checks and their acceptance criteria.

Select checks appropriate to the claim:
- proof audit, counterexample search, or selective Lean formalization;
- dimensional, symmetry, conservation, positivity, and limiting-case checks;
- numerical convergence, error analysis, parameter sensitivity, and independent implementation;
- comparison with benchmark data, experimental response, or independent physical constraints;
- cross-theory mapping and transfer obligations.

Every check must address a named failure mode or support a central claim. Do not append an unlimited checklist after the result is complete.

### 9. Build the manuscript as an argument

Create a section map before drafting. For every section record:
- its logical role;
- the sub-question it answers;
- its principal claim;
- the equation, theorem, figure, table, data, or source supporting it;
- which earlier result it depends on;
- how it advances the central question.

A common theory/phenomenology sequence is: problem and gap → model and kinematics → analytical result → observable spectrum or prediction → parameter space and consistency → conclusion. A mathematical paper may instead proceed from the open problem to definitions, lemmas, the main theorem, proof, and consequences. Adapt the sequence to the field and journal.

The introduction should make the unresolved problem, closest prior work, precise gap, intended contribution, and route through the paper clear. The conclusion should answer the original question using only established results.

### 10. Set completion criteria and close

At the beginning of a substantive project, specify:
- the required result;
- the minimum proof, numerical, physical, or empirical checks;
- the evidence and provenance to preserve;
- success, failure, and inconclusive outcomes;
- the stopping condition and next decision.

Close a stage once its predeclared criteria pass. Reopen it only for a concrete error, new evidence, or a material change. Keep non-blocking future work separate from the current conclusion.

## Domain adaptations

- **Theoretical physics and phenomenology:** problem → mechanism → model/kinematics → analytic result → observable prediction → parameter space and consistency checks.
- **Pure mathematics:** open problem → definitions and known results → key construction/lemmas → theorem and proof → examples, sharpness, and consequences.
- **Numerical or computational science:** scientific question → model and target observable → algorithm → convergence and uncertainty → independent validation → scientific inference.
- **Cross-disciplinary research:** target problem → concept decomposition → common structure and essential differences → explicit mapping → transfer obligations → target-domain result and validation.
- **Experimental or data-driven research:** question and hypothesis → design and response model → data and inference → uncertainty and robustness → interpretation.

These are argument patterns, not fixed templates. Use only the stages relevant to the actual contribution.

## Routing

Use the smallest specialist sequence that can answer the question:
- literature and gap: research-discovery and literature-review;
- structural comparison and transfer: comparative-analysis;
- contribution boundary: originality-assessment;
- model and derivation: theoretical-development;
- proof: proof-verification;
- computation: scientific-computing;
- physical consistency: physics-validation;
- manuscript: academic-writing;
- journal and peer review: journal-publication.

Recover prior project results before recomputing. Follow the active repository's execution and archival policy.

## Required deliverables for project-level work

1. Central research question and motivation.
2. Closest prior work and evidence-backed gap.
3. Intended contribution and mechanism/method chain.
4. Formal setting and assumptions.
5. Main result with derivation or proof location.
6. Observable, mathematical consequence, or application.
7. Predeclared verification criteria and status.
8. Section-level manuscript argument map.
9. Material open dependencies and next decision.

For a quick question or focused check, return only the parts needed. Do not create a large project plan for a small task.

## Quality rules

- The question comes before the model, tool, or calculation.
- Every major section and computation must advance the same central question.
- The main result must be visible and stated at the strongest level established by the evidence.
- Keep exact results, approximations, computed results, interpretations, and hypotheses distinct.
- Do not turn a research paper into a list of tools, scans, constraints, or activities.
- Do not add parameter scans or constraints unless they answer a defined question about the mechanism or its viability.
- Do not force the same manuscript outline across disciplines.
- Reuse reliable prior results with provenance.
- Avoid defensive writing, repeated disclaimers, and unrelated limitations.
- Stop when the predeclared acceptance criteria pass.
