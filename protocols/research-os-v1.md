# Research OS v1 — Operating Protocol

## Purpose

Provide a reusable workflow for research discovery, comparison, originality assessment, theory development, computation, validation, writing, and publication.

## Task routing

- Research question or project direction: research-discovery.
- Comparing papers, concepts, theories, or models: comparative-analysis.
- Establishing the contribution boundary: originality-assessment.
- Mathematical or physical derivation: combine the relevant research skill with explicit proof review.
- Numerical work: follow RESEARCH_COMPUTE_POLICY.md and preserve full provenance.
- Manuscript work: use the publication workflow after scientific claims and evidence are stable.

## Universal evidence labels

Identify each substantive statement as one of:
- Source fact — directly supported by a cited primary source.
- Derived result — follows from displayed assumptions and derivation.
- Computed result — produced by an identified run with provenance.
- Interpretation — reasoned analysis of facts or results.
- Candidate hypothesis — proposed and awaiting verification.
- Open item — required evidence or work not yet completed.

## Project lifecycle

1. Discover and scope.
2. Compare prior work.
3. Define the contribution.
4. Derive or construct the result.
5. Verify analytically, computationally, and physically as appropriate.
6. Write and audit the manuscript.
7. Submit and manage review.

## Completion gates

- G1 Discovery: question, scope, relevant prior work, and acceptance criteria are defined.
- G2 Theory: central derivation or construction is complete and checked.
- G3 Evidence: required computation, convergence/error analysis, and independent validation are complete.
- G4 Manuscript: claims match evidence; figures, references, notation, and declarations are checked.
- G5 Submission: journal fit and submission package are verified.

A gate closes when its predeclared criteria pass. Reopen it only for a concrete error, new evidence, or a material change.

## Research record

Store project-specific source, inputs, native outputs, plots, checksums, provenance, and manuscript artifacts in the corresponding project repository. This repository stores reusable methods and templates, not canonical scientific data for every project.

## Skill routing details

- Mathematical/physical theory construction: theoretical-development.
- Proof audit and Lean correspondence: proof-verification.
- Numerical or symbolic-numeric execution: scientific-computing.
- Literature and conceptual comparisons: comparative-analysis.
- Contribution boundary: originality-assessment.

For a mathematical or physical result, use theoretical-development to formulate the claim, proof-verification to audit its logic, and scientific-computing only when computation contributes evidence. Do not treat these steps as interchangeable.



- Physical consistency and interpretation: physics-validation.
- Manuscript planning, drafting, and editorial audit: academic-writing.
- Journal selection, submission preparation, and peer review: journal-publication.

For a paper, complete the theory and evidence work before the final manuscript audit. Use journal-publication to verify current journal policies from primary sources. Submission actions, author declarations, legal terms, and fees require explicit author authorization.
