# Research OS v1 — Operating Protocol

## Purpose

A reusable, evidence-led workflow for discovery, literature review, theory development, verification, computation, validation, writing, and publication.

## Skill location and activation

The canonical skills are stored under `.agents/skills/<skill-name>/SKILL.md`, the repository-level discovery path used by Codex. Each skill includes `agents/openai.yaml` interface metadata for supported ChatGPT desktop surfaces. In ChatGPT desktop, invoke a skill with `@` or let it match implicitly; in Codex CLI/IDE, use `$skill-name` or `/skills`. For ChatGPT web and Work distribution, package the skills as a private plugin; that distribution step is separate from this repository installation.

## Task routing

1. **Discover:** use research-discovery to define the question, scope, and acceptance criteria.
2. **Review:** use literature-review to retrieve primary sources and build a traceable literature matrix.
3. **Compare:** use comparative-analysis to build theory cards, compare assumptions and structures, classify multi-axis relations, and state what each relation licenses.
4. **Position:** use originality-assessment to establish the precise contribution boundary, including relation, mapping, theorem-transfer, method, and application novelty.
5. **Develop:** use theoretical-development to construct the mathematical or physical result.
6. **Prove:** use proof-verification to audit logic and relation-specific transfer obligations, including Lean correspondence where appropriate.
7. **Compute:** use scientific-computing under RESEARCH_COMPUTE_POLICY.md.
8. **Validate:** use physics-validation for claim-appropriate physical consistency and independent checks.
9. **Write:** use academic-writing after the scientific claims and evidence are stable.
10. **Publish:** use journal-publication to match journals, prepare submission materials, and manage peer review.

Do not mechanically execute all ten stages for every task. Select the smallest sequence that serves the research objective.

## Theory comparison and transfer records

- Use `templates/theory-card.md` for each theory's signature, assumptions, model class, observables, interpretation, boundary conditions, and provenance.
- Use `templates/comparison-matrix.md` to classify differences as essential, transformable, incidental, or unresolved.
- Record relation basis, formal status, theory-level relation, direction, scope, and evidence separately. Multiple facets may coexist; genealogy is recorded separately.
- Use `templates/transfer-certificate.md` for every material inference transferred between theories. An analogy licenses candidate hypotheses; formal theorem transfer requires the corresponding mapping and proof obligations.
- Use `templates/ai-comparison-run.md` when model outputs or model performance are part of the evidence. Preserve prompts, model/version, source corpus snapshot, raw and rejected outputs, and adjudication.
- Use `templates/originality-report.md` to distinguish novelty of the relation, mapping, transferred claim, theorem, method, benchmark, and application.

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

- **G1 Discovery:** question, scope, relevant prior work, and acceptance criteria are defined.
- **G2 Theory:** central derivation or construction is complete and checked.
- **G3 Evidence:** required computation, convergence/error analysis, and independent validation are complete.
- **G4 Manuscript:** claims match evidence; figures, references, notation, and declarations are checked.
- **G5 Submission:** journal fit and submission package are verified.

A gate closes when its predeclared criteria pass. Reopen it only for a concrete error, new evidence, or a material change.

## Scientific record

Store project-specific source, inputs, native outputs, plots, checksums, provenance, and manuscript artifacts in the corresponding project repository. Keep scientific data, plotting source, and generated presentation artifacts as separate archival layers. This repository stores reusable workflows and templates, not canonical scientific data for every project.

## Authorization

Verify changing journal requirements against current primary sources. Do not submit manuscripts, certify author declarations, accept legal terms, or pay fees without explicit author authorization.
