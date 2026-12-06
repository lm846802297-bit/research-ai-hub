# Theory-Relation and Transfer Certificate

One certificate per material transfer claim.

## A. Claim identity

- Certificate ID:
- Research project:
- Source theorem / equation / empirical claim:
- Target claim:
- Responsible researcher:
- Independent reviewer:

## B. Exact source and target

- Source theory ID and version:
- Source DOI / URL / repository and exact location:
- Target theory ID and version:
- Target DOI / URL / repository and exact location:
- Source and target card SHA-256:

## C. Relation and mapping

- Relation basis:
- Formal relation type:
- Theory-level relation:
- Direction:
- Scope and validity conditions:
- Mapping witness \(\mu\):
- Preserved structure:
- Non-preserved structure:
- Assumptions and boundary conditions:
- Alternative mappings considered:

## D. Transfer statement

Represent the proposed transfer as

\[
\mathsf X=(\varphi_s,\mu,\rho,\varphi_t,\mathcal A,\mathcal O),
\]

where \(\varphi_s\) is the source claim, \(\mu\) the mapping, \(\rho\) the relation, \(\varphi_t\) the target claim, \(\mathcal A\) the assumptions, and \(\mathcal O\) the obligations.

- Source premise(s):
- Proposed target conclusion:
- Transfer rule:
- Why this relation licenses the proposed inference:
- What the relation does not license:

## E. Proof and validation obligations

- [ ] Source statement and definitions verified.
- [ ] Mapping domain/codomain and direction explicit.
- [ ] Claimed preservation properties proved.
- [ ] Non-preserved features and scope restrictions recorded.
- [ ] Required target assumptions established.
- [ ] Proof translation / inference preservation established, if theorem transfer is claimed.
- [ ] Boundary, regularity, unit, and limiting conditions checked where relevant.
- [ ] Counterexamples and negative controls considered.
- [ ] Independent proof, computation, experiment, or domain review completed as appropriate.

## F. Relation-specific checks

- **Analogy:** licenses candidate hypotheses; it does not by itself authorize theorem import.
- **Homomorphism:** transfer only properties proved invariant under the selected signature and map.
- **Embedding:** establish injectivity and the required preservation/reflection conditions.
- **Isomorphism:** establish bijectivity and preservation by the map and inverse; empirical interpretation still needs a bridge argument.
- **Theory interpretation:** define a compositional translation \(\tau\), prove translated source axioms in the target, and preserve the relevant inference rules. A sufficient proof-theoretic route is
  \[
  T_s\vdash\varphi\quad\Longrightarrow\quad T_t\vdash\tau(\varphi).
  \]
- **Generalization / specialization:** establish the translated entailment or model-class relation and exact parameter restrictions.
- **Complementarity / competition:** check compatibility, bridge rules, common observables, and discriminating predictions.
- **Mechanistic / interventional analogy:** check causal roles, intervention semantics, temporal ordering, and domain-specific evidence.

## G. Counterexamples and independent validation

- Candidate counterexamples:
- Failed preservation conditions:
- Independent derivation / proof:
- Lean source and build record:
- Numerical implementation and raw output:
- Experimental / observational evidence:
- Independent reviewer conclusion:

## H. Evidence and disposition

Relation status flags (record independently):
- [ ] CANDIDATE
- [ ] SOURCE_CHECKED
- [ ] MAPPING_CHECKED
- [ ] RELATION_ESTABLISHED
- [ ] TRANSFER_PROVED
- [ ] EMPIRICALLY_SUPPORTED
- [ ] REPLICATED

Optional comparison evidence grade:
- E0: AI/researcher suggestion, no source check.
- E1: primary-source definitions and claims checked.
- E2: mapping and preserved/non-preserved structure checked.
- E3: formal obligations completed.
- E4: independent numerical or empirical validation completed.
- E5: independent replication and originality review completed.

Grades are not interchangeable across evidence types. A numerical result does not prove a formal theorem; a proof does not establish empirical adequacy. Record only grades supported by the actual evidence.

- Accepted claims:
- Rejected claims:
- Unresolved obligations:
- Final disposition:
- Evidence artifact locations and SHA-256:
