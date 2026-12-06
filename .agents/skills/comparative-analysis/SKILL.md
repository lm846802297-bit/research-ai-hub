---
name: comparative-analysis
description: Compare scientific papers, concepts, theories, mathematical results, or physical models. Identify shared structure, essential differences, multi-axis theoretical relations, and which inferences those relations license.
---

# Comparative Analysis

## Objective

Build an auditable comparison that explains what objects share, which structures and assumptions are preserved or changed, what relation is supported, and which candidate inferences that relation licenses.

## Workflow

1. **Identify comparison objects.** Record exact titles, versions, authors, publication status, primary-source locations, and the comparison question.
2. **Build theory cards.** For each theory, record its formal signature, assumptions/axioms, model class, observables/outputs, interpretation, boundary/validity conditions, and provenance. Use `templates/theory-card.md`. Mark unknown or disputed fields explicitly; do not silently fill them from general knowledge.
3. **Extract independently.** Record each theory's research question, definitions, notation, assumptions, mathematical structure, method, results, evidence, interpretation, and scope before normalizing terminology.
4. **Build common comparison coordinates.** Compare objects, definitions, formal signature, state space, axioms, operators, boundary/regularity conditions, units/scales, invariants, observables, mechanisms, interpretation, empirical range, genealogy, and possible transfers. Use `templates/comparison-matrix.md`.
5. **Identify shared structure.** Separate lexical overlap from shared conceptual role, function, mathematical form, causal mechanism, prediction, intervention, or empirical behavior.
6. **Classify differences.** Mark each as essential, transformable, incidental, or unresolved. State its consequence for the proposed relation and any transfer.
7. **Type the relation on multiple axes.** Record separately:
   - basis of correspondence: lexical/semantic, conceptual-role, functional, mathematical, causal/mechanistic, predictive, interventional, empirical, historical/genealogical, or ontological;
   - formal status: resemblance, analogy, partial structural correspondence, homomorphism, embedding, isomorphism, theory interpretation, or definitional equivalence;
   - theory-level relation: generalization, specialization, complementarity, competition, or unresolved;
   - direction, scope, assumptions, and evidence status.
   
   A pair may have several simultaneous relation facets. Do not force all relations into one mutually exclusive label. Record historical/genealogical dependence separately from formal similarity.
8. **Test the mapping.** State domain, codomain, mapping witness, preserved and non-preserved structure, unmatched features, assumptions, boundary conditions, and failure conditions. Seek counterexamples.
9. **Authorize candidate inferences.** State the source premise, proposed target claim, relation-specific transfer rule, proof/empirical obligations, and what the relation does not authorize. Use `templates/transfer-certificate.md` for any material transfer claim.
10. **Derive implications.** Explain consequences for theorem transfer, model predictions, interpretation, or research design. Generate new questions only when a concrete structural relation supports them.
11. **Verify.** Return to original papers, equations, data, and appendices. Do not rely on secondary summaries alone.

## Relation-specific defaults

- **Lexical coincidence:** licenses disambiguation only.
- **Analogy:** licenses candidate hypotheses; not theorem import by itself.
- **Partial correspondence:** licenses claims only about the mapped substructure and stated domain.
- **Homomorphism:** transfers only properties proved invariant under the selected signature and map.
- **Embedding:** requires injectivity and the relevant preservation/reflection conditions.
- **Isomorphism:** supports bidirectional structural equivalence in the chosen signature; empirical interpretation needs a separate bridge.
- **Theory interpretation:** requires a compositional translation, proofs of translated source axioms in the target, and preservation of the relevant inference rules.
- **Generalization/specialization:** requires a precise translated entailment or model-class relation and explicit parameter restrictions.
- **Complementarity/competition:** requires compatibility or a common discriminating prediction, respectively.
- **Mechanistic/interventional correspondence:** requires causal-role, intervention-semantic, and domain-specific checks.
- **Historical/genealogical dependence:** informs provenance and novelty; it does not by itself authorize theorem transfer.

## Required deliverables

1. Theory cards with source locations and explicit unknowns.
2. Concept table with exact definitions and operational distinctions.
3. Comparison matrix with essential/transformable/incidental/unresolved differences.
4. Multi-axis relationship record and graph with direction and scope.
5. Mapping record with preserved and non-preserved structure.
6. Transfer authorization and proof/validation obligations for each proposed inference.
7. Candidate research questions, clearly marked as hypotheses.
8. Source-verification ledger with page, section, equation, or data locations.

## Evidence and status

For each comparison, distinguish candidate, source-checked, mapping-checked, relation-established, transfer-proved, empirically-supported, and replicated claims. These are separate claim statuses, not synonyms.

For relation comparisons, an optional E0-E5 evidence grade may be used:
- E0: suggestion without source check;
- E1: primary-source definitions and claims checked;
- E2: mapping and preserved/non-preserved structure checked;
- E3: formal obligations completed;
- E4: independent numerical or empirical validation completed;
- E5: independent replication and originality review completed.

Do not treat grades as interchangeable across evidence types. A numerical result does not prove a formal theorem; a proof does not establish empirical adequacy.

## Quality checks

- Shared terminology does not establish shared concepts.
- Similar conclusions do not establish equivalence.
- Preserve quantifiers, domains, parameter restrictions, units, and boundary conditions.
- Do not promote an analogy to a formal morphism without the required preservation proof.
- Mark missing evidence as undetermined rather than guessing.
- Keep source facts, analytical judgments, and hypotheses distinct.
