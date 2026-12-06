---
name: proof-verification
description: Audit mathematical derivations and proofs for logical validity, hidden assumptions, quantifier errors, missing cases, and formalizability. Use before relying on a proof as a central research result.
---

# Proof Verification

## Objective

Determine whether a mathematical claim follows rigorously from its stated hypotheses, and produce an auditable record of the proof checks actually performed.

## Workflow

1. **Normalize the claim.** Rewrite the theorem with explicit objects, domains, hypotheses, quantifiers, and conclusion. Resolve ambiguous notation.
2. **Check prerequisite results.** Verify every cited lemma, identity, definition, and imported theorem. Record exact source or library version where relevant.
3. **Build a dependency map.** Break the proof into lemmas and inference steps. Mark which steps are elementary, which use established results, and which carry the main argument.
4. **Audit each inference.** Check algebra, inequalities, limits, differentiation/integration exchanges, convergence, compactness, regularity, existence/uniqueness, and domain restrictions as applicable.
5. **Search for failure modes.** Test boundary cases, equality cases, degenerate parameters, empty domains, singular points, sign changes, endpoint behavior, and counterexamples to intermediate claims.
6. **Check logical structure.** Verify quantifier order, implication direction, use of contraposition, induction hypotheses, circular dependencies, and whether conclusions are stronger than the premises.
7. **Reconstruct independently.** Where feasible, derive the central step by a second route or reduce it to a known theorem with explicit hypotheses.
8. **Formalize selectively.** If Lean is appropriate, translate the mathematical statement faithfully, pin Lean and Mathlib versions, and map paper hypotheses to Lean assumptions. Run a clean build in the declared environment. A successful build verifies the formalized statement, not automatically the correspondence between that statement and the paper.
9. **Classify findings.** Mark each item as verified, verified under an added hypothesis, incomplete, false (with counterexample), or not checked.
10. **Close against predeclared criteria.** Report whether the proof passes the original acceptance standard. Do not expand the audit without a concrete issue.

## Required deliverables

- Normalized theorem statement.
- Hypothesis and definition ledger.
- Proof dependency graph or lemma list.
- Step-by-step audit table with exact locations.
- Boundary/equality/degenerate-case checks.
- Independent derivation or counterexample record.
- Lean source/build record when formalization is used.
- Final verdict and only material remaining work.

## Lean-specific requirements

- Record exact Lean version, Mathlib revision, toolchain file, and dependency lock state.
- Build from a clean checkout/environment.
- Preserve the source commit and build log.
- Check that the formal theorem has the same quantifiers, assumptions, definitions, and conclusion as the paper theorem.
- Do not treat placeholders, axioms, untrusted external oracles, or weakened statements as a completed proof; disclose any such dependency explicitly.
- Separate formal compilation success from mathematical correspondence review.

## Quality rules

- A proof sketch is not a complete proof.
- Numerical verification is not a substitute for a general proof.
- A Lean build is evidence only for the formalized proposition.
- Do not report unchecked steps as verified.
- State an actual error directly and provide the smallest valid correction.
