# AI-Assisted Comparative Research Run Record

## Run identity

- Run ID: \`AICR-RUN-ROBIN-QM-001\`
- Research question: Which mathematical and physical claims from homogeneous Robin diffusion transfer to a quantum Robin Hamiltonian on the same real boundary domain?
- Comparison pair: \`TD-ROBIN-HOM\` ↔ \`TQ-ROBIN-HAM\`
- Protocol: Research OS v1.1.0 / relation-aware comparison
- Acceptance criteria: \`PILOT_REPORT.md\`, Section 1
- Date: 2026-12-08
- Responsible researcher: project owner
- Independent annotators/adjudicator: not yet assigned

## Source corpus

| Source | Version/location | SHA-256 or stable identifier |
|---|---|---|
| Robin diffusion manuscript PDF | Private \`robin-capture-jsp\` archive; §2, Theorem 1 | \`52b4865f78bee6a366690dfb787534c1a540d5e091120a84b8ed4d378f976f58\` |
| Robin diffusion working TeX | Library extraction; lines 32–50 | \`5dd557ebc9e16af0aed12c4fac291adf5a03b0a90e8df73a91b744771b4aa7c9\` |
| Arendt | *Evolution Equations Governed by Elliptic Operators*, §3.4, Theorem 3.4.8 | https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.020/arendt/downloads/Evolution_Equations_Governed_by_Elliptic_Operators.pdf |
| Frank & Geisinger | arXiv:1208.2327v1 (2012), §1, Eqs. (1.1)–(1.2) | DOI: 10.1007/s13373-012-0028-5 |
| AICR methodology source | \`ai-assisted-comparative-research-v0.2.1.zip\` | \`f3bde3a64cd85b2058f172e8e131b4ec50e779e74f6fd56460df46fd80015a55\` |

## AI execution provenance

- Provider: OpenAI
- Product: ChatGPT
- Model: GPT-6.2
- Exact model snapshot: not exposed by the product interface
- Inference parameters: not exposed
- Research OS plugin: v1.1.0, private Workspace plugin
- Canonical Research OS source commit: \`49c6fee9bbf6752a25f6b6351159188c9a88cd15\`
- Prompt file: \`pilot-prompt.md\`
- Prompt SHA-256: \`aacf616786c99f67d4726c5b5a401213f70e7cdf8945f0d011165dfcd36f055c\`
- Tools used: Files retrieval, web primary-source inspection, GitHub repository operations
- Numerical code: not run
- Human edits: structured records and derivations archived in the files listed below
- Rejected outputs: no separate raw-output rejection log was created in this single conversational pilot

## Evaluation condition

- Condition: structured AICR / relation-aware workflow
- Human-only baseline: not run
- Generic LLM baseline: not run
- Free-form LLM comparison baseline: not run
- Gold relation record: this is a known-positive operator correspondence plus a negative-control model distinction; independent expert annotation remains pending

## Outputs

| Artifact | Purpose |
|---|---|
| \`theory-card-diffusion.md\` | Source theory representation |
| \`theory-card-quantum.md\` | Target theory representation |
| \`comparison-and-mapping.md\` | Comparison matrix, operator map, semigroup relation, and physical non-transfer |
| \`relationship-map.md\` | Typed relation graph |
| \`transfer-certificate.md\` | Authorized spectral transfer and rejected physical transfer |
| \`PILOT_REPORT.md\` | Acceptance, provenance, and outcome |

## Evaluation outcome

- Positive relation identified: same Robin Laplacian up to unitary identification and positive scaling.
- Mapping: \(U f=D^{-1/2}f\), from \(L^2(D^{-1}dx)\) to \(L^2(dx)\).
- Authorized transfer: eigenfunctions, spectral ordering, multiplicities, spectral gaps under scaling, min–max inequalities, and the imaginary-time semigroup.
- Rejected transfer: real-time quantum interpretation of diffusion wall-capture probabilities and the one-crossing theorem.
- Negative control: natural-scale and Fick heterogeneous diffusion are distinguished by the additional \(D'(x)\partial_x\) term.
- Relation evidence: E3 for the analytic operator mapping.
- Empirical evidence: not applicable.
- Replication: not performed.
- New scientific result: none.

## Metrics

No benchmark accuracy or performance metric is reported. This run tests whether the workflow produces a source-grounded mapping, states its scope, authorizes the correct mathematical transfer, and rejects the physically mismatched transfer.

## Reproducibility and limitations of this run

- Source document hashes, prompt hash, model name, and Research OS source commit are recorded.
- Product-level inference parameters and an immutable backend model snapshot were unavailable.
- The analysis was analytic; no numerical program was executed.
- Independent expert annotation and a baseline comparison were not part of this pilot.
- The result validates this worked example only; it does not estimate general AICR benchmark performance.
