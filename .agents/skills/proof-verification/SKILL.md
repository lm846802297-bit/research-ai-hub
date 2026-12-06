---
name: proof-verification
description: Audit mathematical derivations and proofs for logical validity, hidden assumptions, quantifier errors, missing cases, theorem-transfer obligations, and formalizability.
---

# Proof Verification

## Objective

Determine whether a mathematical claim follows rigorously from its stated hypotheses, including when a result is transferred between theories through an explicit mapping or interpretation.

## Workflow

1. **Normalize the claim.** Rewrite the theorem with explicit objects, domains, hypotheses, quantifiers, and conclusion.
2. **Check prerequisite results.** Verify every cited lemma, identity, definition, and imported theorem. Record exact source or library version.
3. **Build a dependency map.** Break the proof into lemmas and inference steps; identify the central argument and all external dependencies.
4. **Audit each inference.** Check algebra, inequalities, limits, differentiation/integration exchanges, convergence, compactness, regularity, existence/uniqueness, and domain restrictions as applicable.
5. **Search for failure modes.** Test boundary/equality/degenerate cases, singular points, sign changes, endpoint behavior, and counterexamples.
6. **Check logical structure.** Verify quantifier order, implication direction, contraposition, induction hypotheses, circular dependencies, and whether the conclusion is stronger than the premises.
7. **Reconstruct independently.** Where feasible, derive the central step by a second route or reduce it to a known theorem with explicit hypotheses.
8. **Audit theory-to-theory transfers when present.** Require a transfer certificate from `templates/transfer-certificate.md`. Verify:
   - the exact source theorem and target claim;
   - source/target theory versions and formal signatures;
   - mapping domain, codomain, direction, and scope;
   - relation type and the properties it actually preserves;
   - all assumptions, boundary conditions, and non-preserved features;
   - the transfer rule and each proof obligation.
   
   Relation-specific checks:
   - homomorphism: prove preservation for the selected operations/relations and invariance of the transferred property;
   - embedding: additionally prove injectivity and the required reflection conditions;
   - isomorphism: prove bijectivity and preservation by the inverse;
   - theory interpretation: define a compositional formula translation \(\tau\), prove each translated source axiom in the target, and verify preservation of the inference rules. A sufficient route is
     \[
     T_s\vdash\varphi\quad\Longrightarrow\quad T_t\vdash\tau(\varphi).
     \]
   - generalization/specialization: prove the relevant translated entailment or model-class relation and state parameter restrictions.
   
   Analogy or partial correspondence alone does not establish theorem transfer.
9. **Formalize selectively.** If Lean is appropriate, translate the mathematical statement faithfully, pin Lean and Mathlib versions, and map paper hypotheses to Lean assumptions. Run a clean build. A successful build verifies the formalized statement, not automatically its correspondence to the paper or source theory.
10. **Classify findings.** Mark each obligation verified, verified under an added hypothesis, incomplete, false (with counterexample), or not checked.
11. **Close against predeclared criteria.** Report whether the original acceptance standard passes. Do not expand the audit without a concrete issue.

## Required deliverables

- Normalized theorem statement.
- Hypothesis and definition ledger.
- Proof dependency graph or lemma list.
- Step-by-step audit table with exact locations.
- Boundary/equality/degenerate-case checks.
- Independent derivation or counterexample record.
- Transfer certificate and obligation status when relevant.
- Lean source/build record when formalization is used.
- Final verdict and only material remaining work.

## Lean-specific requirements

- Record exact Lean version, Mathlib revision, toolchain file, and dependency lock state.
- Build from a clean checkout/environment.
- Preserve source commit and build log.
- Check that the formal theorem has the same quantifiers, assumptions, definitions, and conclusion as the paper theorem.
- Do not treat placeholders, axioms, untrusted external oracles, or weakened statements as a completed proof; disclose such dependencies explicitly.
- Separate formal compilation success from mathematical correspondence review.

## Quality rules

- A proof sketch is not a complete proof.
- Numerical verification is not a substitute for a general proof.
- A Lean build is evidence only for the formalized proposition.
- Do not report unchecked steps as verified.
- State an actual error directly and provide the smallest valid correction.
