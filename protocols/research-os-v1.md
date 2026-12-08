# Research OS v1.2 — Problem-Driven Operating Protocol

## Purpose

Research OS organizes research as a connected argument from an unresolved scientific or mathematical question to a precise contribution, its consequences, independent verification, and a coherent manuscript. The specialist skills provide the methods; the problem-driven architecture determines why and in what order they are used.

## Core research chain

Use the smallest relevant portion of:

**Unresolved problem → precise gap → proposed mechanism or method → formal setup → derivation or analysis → central result → observable or mathematical consequence → quantitative and independent verification → manuscript argument.**

This is a logical dependency chain, not a mandatory section outline. Adapt it to the discipline. For a small question, skip project-level planning and answer directly.

## Skill location and activation

The canonical skills are stored under .agents/skills/<skill-name>/SKILL.md, the repository-level discovery path used by Codex. Each skill includes agents/openai.yaml interface metadata for supported ChatGPT desktop surfaces. In ChatGPT desktop, invoke a skill with @ or let it match implicitly; in Codex CLI/IDE, use $skill-name or /skills. For ChatGPT web and Work distribution, package the skills as a private plugin; that distribution step is separate from this repository installation.

## Task routing

1. **Frame:** use problem-driven-research for a new research direction, project-level task, or paper architecture. State the question, motivation, exact gap, contribution strategy, result, consequence, and acceptance criteria.
2. **Discover:** use research-discovery to locate the gap and prioritize the smallest decisive next question.
3. **Review:** use literature-review to retrieve primary sources and build a traceable, question-focused literature map.
4. **Compare:** use comparative-analysis to compare assumptions and structures, classify multi-axis relations, and state which inferences each relation licenses.
5. **Position:** use originality-assessment to establish the precise contribution boundary, including relation, mapping, theorem-transfer, method, and application novelty.
6. **Develop:** use theoretical-development to construct the mathematical or physical result in dependency order.
7. **Prove:** use proof-verification to audit logic and relation-specific transfer obligations, including Lean correspondence where appropriate.
8. **Compute:** use scientific-computing under RESEARCH_COMPUTE_POLICY.md, with each computation tied to a named claim or observable.
9. **Validate:** use physics-validation for claim-appropriate physical consistency and independent checks.
10. **Write:** use academic-writing after the contribution and evidence are stable; map every section to a sub-question and supporting claim.
11. **Publish:** use journal-publication to match journals, prepare submission materials, and manage peer review.

Do not mechanically execute every stage. Select the smallest skill sequence that can answer the central question. Do not run a calculation, parameter scan, or literature search unless it affects the result, interpretation, viability, or a predeclared verification criterion.

## Manuscript architecture

A paper should read as a logical progression, not a diary of work performed.

- Introduction: unresolved problem, closest prior work, exact gap, central question, and contribution.
- Formal setup: model, definitions, assumptions, conventions, and method.
- Core result: derivation, theorem, mechanism, or analytical prediction.
- Consequence: observable, experimental signature, mathematical corollary, or application.
- Verification: decisive proof, numerical, empirical, or physical checks; parameter-space and consistency analysis when relevant.
- Conclusion: direct answer to the original question and the significance of the established result.

Adapt the sequence and headings to the field. In pure mathematics, for example, the main theorem and proof may organize the paper; in computational science, convergence and uncertainty analysis may be central.

For project-level work, use the research-architecture template to map each section's role, sub-question, claim, evidence, dependencies, and transition.

## Theory comparison and transfer records

- Use templates/theory-card.md for each theory's signature, assumptions, model class, observables, interpretation, boundary conditions, and provenance.
- Use templates/comparison-matrix.md to classify differences as essential, transformable, incidental, or unresolved.
- Record relation basis, formal status, theory-level relation, direction, scope, and evidence separately. Multiple facets may coexist; genealogy is recorded separately.
- Use templates/transfer-certificate.md for every material inference transferred between theories. An analogy licenses candidate hypotheses; formal theorem transfer requires the corresponding mapping and proof obligations.
- Use templates/ai-comparison-run.md when model outputs or model performance are part of the evidence. Preserve prompts, model/version, source corpus snapshot, raw and rejected outputs, and adjudication.
- Use templates/originality-report.md to distinguish novelty of the relation, mapping, transferred claim, theorem, method, benchmark, and application.

## Universal evidence labels

Identify substantive statements as:
- **Source fact:** directly supported by a cited primary source.
- **Derived result:** follows from displayed assumptions and derivation.
- **Computed result:** produced by an identified run with provenance.
- **Interpretation:** reasoned analysis of facts or results.
- **Candidate hypothesis:** proposed and awaiting verification.
- **Open item:** required evidence or work not yet completed.

For theory comparisons, optional E0-E5 evidence grades may be used as described in comparative-analysis. They do not replace the distinct status of proof, numerical validation, empirical support, or replication.

## Project lifecycle and completion gates

- **G0 Problem:** central question, motivation, scope, and decision target are clear.
- **G1 Gap and contribution:** closest prior work and exact unresolved point are documented; intended contribution and route are explicit.
- **G2 Theory:** central derivation, theorem, mechanism, or construction is complete and checked.
- **G3 Consequence and evidence:** the result is connected to an observable or mathematical consequence; predeclared numerical, empirical, or independent physical checks pass.
- **G4 Manuscript:** every section advances the central question; claims, equations, figures, references, notation, and writing pass the fixed audit.
- **G5 Submission:** journal fit and submission package are verified.

A gate closes when its predeclared criteria pass. Reopen it only for a concrete error, new evidence, or a material change.

## Scientific record

Store project-specific source, inputs, native outputs, plots, checksums, provenance, and manuscript artifacts in the corresponding project repository. Keep scientific data, plotting source, and generated presentation artifacts as separate archival layers. This repository stores reusable workflows and templates, not canonical scientific data for every project.

## Authorization

Verify changing journal requirements against current primary sources. Do not submit manuscripts, certify author declarations, accept legal terms, or pay fees without explicit author authorization.
