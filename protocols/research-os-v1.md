# Research OS v1 — Operating Protocol

## Purpose

A reusable, evidence-led workflow for discovery, literature review, theory development, verification, computation, writing, and publication.

## Skill location and activation

The canonical skills are stored under `.agents/skills/<skill-name>/SKILL.md`, the repository-level discovery path used by Codex. Each skill includes `agents/openai.yaml` interface metadata for supported ChatGPT desktop surfaces. In ChatGPT desktop, invoke a skill with `@` or let it match implicitly; in Codex CLI/IDE, use `$skill-name` or `/skills`. For ChatGPT web and Work distribution, package the skills as a private plugin; that distribution step is separate from this repository installation.

## Task routing

1. **Discover:** use research-discovery to define the question, scope, and acceptance criteria.
2. **Review:** use literature-review to retrieve primary sources and build a traceable literature matrix.
3. **Compare:** use comparative-analysis to identify shared structure, essential differences, and typed theoretical relations.
4. **Position:** use originality-assessment to establish the precise contribution boundary.
5. **Develop:** use theoretical-development to construct the mathematical or physical result.
6. **Prove:** use proof-verification to audit logic and Lean correspondence where appropriate.
7. **Compute:** use scientific-computing under RESEARCH_COMPUTE_POLICY.md.
8. **Validate:** use physics-validation for claim-appropriate physical consistency and independent checks.
9. **Write:** use academic-writing after the scientific claims and evidence are stable.
10. **Publish:** use journal-publication to match journals, prepare submission materials, and manage peer review.

Do not mechanically execute all ten stages for every task. Select the smallest sequence that serves the research objective.

## Universal evidence labels

Identify substantive statements as:
- **Source fact:** directly supported by a cited primary source.
- **Derived result:** follows from displayed assumptions and derivation.
- **Computed result:** produced by an identified run with provenance.
- **Interpretation:** reasoned analysis of facts or results.
- **Candidate hypothesis:** proposed and awaiting verification.
- **Open item:** required evidence or work not yet completed.

## Project lifecycle and completion gates

- **G1 Discovery:** question, scope, relevant prior work, and acceptance criteria are defined.
- **G2 Theory:** central derivation or construction is complete and checked.
- **G3 Evidence:** required computation, convergence/error analysis, and independent validation are complete.
- **G4 Manuscript:** claims match evidence; figures, references, notation, and declarations are checked.
- **G5 Submission:** journal fit and submission package are verified.

A gate closes when its predeclared criteria pass. Reopen it only for a concrete error, new evidence, or a material change.

## Scientific record

Store project-specific source, inputs, native outputs, plots, checksums, provenance, and manuscript artifacts in the corresponding project repository. This repository stores reusable workflows and templates, not canonical scientific data for every project.

## Authorization

Verify changing journal requirements against current primary sources. Do not submit manuscripts, certify author declarations, accept legal terms, or pay fees without explicit author authorization.
