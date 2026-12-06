# Research OS v1.1 — Absorption Audit

**Date:** 2026-12-07  
**Base:** Research OS v1.0.0, main commit `a364f3587a5db4a4f80c0043d55de4722787abab`  
**Purpose:** Compare the older Research OS source package and the AI-Assisted Comparative Research methodology package with the current ten-skill system; integrate reusable capabilities without conflating the research-methodology project with the general Research OS.

## 1. Sources inspected

### A. Earlier Research OS source package

- File: `research-os-v1.zip`
- SHA-256: `991bd63f4aecc8901b729a3d7a30f5d7f1ef3a7c7d155a8379a3ba797e3cb98d`
- Inventory: 11 files, 15,985 uncompressed bytes.
- Contents:
  - Three skills: research-discovery, comparative-analysis, originality-assessment.
  - Global AGENTS.md.
  - Protocols: research workflow, scientific quality, reproducible computing.
  - Templates: comparison matrix, computation provenance, originality report.

This is the matching earlier Research OS source package located in the user's file library. The archive does not contain a ChatGPT plugin manifest or plugin ID; therefore this is a source-content comparison, not a direct binary audit of the installed right-hand UI card.

### B. AI-Assisted Comparative Research methodology package

- File: `ai-assisted-comparative-research-v0.2.1.zip`
- SHA-256: `f3bde3a64cd85b2058f172e8e131b4ec50e779e74f6fd56460df46fd80015a55`
- Inventory: 14 files, 96,304 uncompressed bytes.
- Working title: *AI-Assisted Comparative Research as a Method of Scientific Discovery*.
- First-paper focus: *From Analogy to Theorem Transfer: A Benchmark and Validation Protocol for AI-Assisted Cross-Disciplinary Research*.
- Status in the package: Phase 1 theoretical framework and focused, non-exhaustive prior-art review.

The package proposes a 60-pair pilot benchmark (20 known-positive, 20 negative-control, 20 partial/ambiguous pairs), four comparison conditions, and relation/transfer metrics. These are proposed designs, not completed benchmark results. The package explicitly states that the prior-art review is not systematic/exhaustive and that the method has not yet been experimentally validated.

## 2. What is already covered by Research OS v1.0

The earlier three-skill framework has been expanded into ten canonical skills under `.agents/skills/`. The old global execution and quality rules are retained through the root agent instructions and `RESEARCH_COMPUTE_POLICY.md`.

The following earlier features are already present or superseded:
- bounded research stages and acceptance gates;
- primary-source verification and separation of facts, analysis, hypotheses, and open items;
- source/input hashes, runtime/hardware/parameters, native outputs, convergence/error analysis, and independent validation;
- local-primary-computation policy and GitHub Actions as independent verification;
- reuse of reliable historical results and PR-based archival;
- separate computed, archived, numerically validated, and physically validated statuses.

The old reproducibility protocol is therefore not copied verbatim; the current compute policy and scientific-computing skill provide the authoritative implementation.

## 3. High-value capabilities absorbed in this PR

### A. Theory cards

A reusable theory record now separates:
- formal signature;
- assumptions and axioms;
- model class;
- observables and outputs;
- interpretation;
- boundary and validity conditions;
- source provenance.

This prevents missing assumptions from being silently filled during comparison.

### B. Multi-axis relation typing

A theory pair is no longer forced into one flat label. The comparison record separates:
- basis of correspondence;
- formal status;
- theory-level relation;
- direction;
- scope;
- evidence status;
- historical/genealogical dependence.

Multiple relation facets may coexist. Historical dependence is recorded separately from formal similarity.

### C. Difference classification

Differences are classified as:
- essential;
- transformable;
- incidental;
- unresolved.

Each class has an explicit consequence for the claimed relation and any downstream transfer.

### D. Transfer authorization

The comparison workflow now records what each relation licenses:
- analogy generates candidate hypotheses;
- homomorphism transfers only properties proved invariant under the selected signature and map;
- embedding requires injectivity and relevant preservation/reflection conditions;
- isomorphism requires bijective preservation in both directions;
- theory interpretation requires formula translation, translated source axioms proved in the target, and inference preservation;
- generalization/specialization requires an explicit entailment or model-class relation;
- complementarity/competition requires compatibility or discriminating predictions.

A transfer certificate records the source claim, mapping, relation, target claim, assumptions, proof obligations, counterexamples, and independent validation.

### E. Relation-specific evidence status

The workflow distinguishes candidate, source-checked, mapping-checked, relation-established, transfer-proved, empirically-supported, and replicated claims. Optional E0-E5 grades are scoped to theory-relation comparisons and do not replace the distinct proof, numerical, empirical, and replication statuses.

### F. AI-comparison provenance

A dedicated run template records model/provider/version, prompts and hashes, source-corpus snapshot, normalized theory-card hashes, tool versions, raw and rejected outputs, human edits, and adjudication.

### G. Reusable templates

Added:
- theory card;
- theory comparison matrix;
- theory-transfer certificate;
- AI comparison run record;
- computation provenance;
- originality report.

## 4. Skills updated

- `comparative-analysis`: theory cards, multi-axis relations, difference classes, relation-specific inference permissions, and evidence statuses.
- `proof-verification`: explicit audit of theory-transfer obligations and translation-preserving proofs.
- `originality-assessment`: separates novelty of relation, mapping, transferred claim, theorem, method, benchmark, and application; adds genealogy/dependence checks.
- `physics-validation`: adds causal-role, intervention-semantic, temporal-order, and domain-specific checks for transferred mechanisms.

## 5. Deliberately kept separate

The proposed AICR benchmark programme is a distinct research-methodology project, not a generic Research OS runtime feature. Its 60-pair pilot, four baselines, metrics, gold annotations, and inter-annotator adjudication remain research proposals until actually executed.

No benchmark accuracy, performance improvement, or independent validation claim is added to Research OS by this absorption. The Research OS now contains reusable templates and workflows that could support such a study.

## 6. Acceptance checks

- [x] Both source ZIPs inspected by extracting and reading their contents.
- [x] Source archive SHA-256 values recorded.
- [x] Existing Research OS capabilities distinguished from genuinely new additions.
- [x] Six reusable templates created.
- [x] Comparative-analysis and proof-verification updated with relation-specific transfer logic.
- [x] Originality assessment and physics validation updated with the relevant distinctions.
- [x] Operating protocol, skill catalog, README, and AGENTS.md updated.
- [x] AICR benchmark proposal kept separate from completed Research OS capabilities.
- [ ] Review PR before merge.
