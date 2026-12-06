# Repository instructions — Research AI Hub

These instructions are mandatory for agents and contributors.

## Research execution architecture

Before orchestrating or performing research computations, read [RESEARCH_COMPUTE_POLICY.md](RESEARCH_COMPUTE_POLICY.md).

- Select primary compute by active mode: ordinary GPT chat uses the ChatGPT-provided Linux environment; Codex/Work may use either the user's Windows local environment or a GPT-managed cloud computer, depending on the actual execution target.
- GitHub is the canonical versioned archive for source, inputs, run manifests, native outputs, plots, checksums, and validation evidence.
- GitHub Actions is reserved for independent verification, regression tests, and CI. Do not route the primary calculation to Actions by default.
- If a task requires an external research backend or specialized toolchain unavailable in the selected primary environment, designate that backend explicitly in the task/run manifest and record its provenance. Do not describe remote execution as local execution.
- Distinguish orchestration success from actual scientific execution, numerical validation, and physical validation. A successful agent or workflow response is not itself evidence that a calculation ran or that a physical result is correct.
- Preserve exact source revisions, input hashes, parameters, environment, outputs, and validation status for every substantive run.
- Never expose or commit API keys, tokens, credentials, private data, or machine-specific secrets.

## Research OS skill routing

For research tasks, consult `protocols/research-os-v1.md` and route to the relevant skill:
- `skills/research-discovery/SKILL.md`
- `skills/comparative-analysis/SKILL.md`
- `skills/originality-assessment/SKILL.md`

These workflows supplement this repository's compute and provenance policy. They do not override it. Apply the skill workflow, keep project-specific scientific artifacts in their owning repositories, and use reviewed pull requests for changes.

## Expanded Research OS skill routing

- Theory construction: `skills/theoretical-development/SKILL.md`
- Mathematical proof and Lean audit: `skills/proof-verification/SKILL.md`
- Reproducible scientific computation: `skills/scientific-computing/SKILL.md`

Use the scientific-computing skill together with RESEARCH_COMPUTE_POLICY.md. The policy remains authoritative for execution environment, provenance, archival, and Actions responsibilities.



## Validation, writing, and publication routing

- Physical consistency and independent physical checks: `skills/physics-validation/SKILL.md`
- Manuscript structure, drafting, claim-to-evidence audit, and defensive-writing review: `skills/academic-writing/SKILL.md`
- Journal matching, submission package, and peer-review response: `skills/journal-publication/SKILL.md`

Verify changing journal requirements against current primary sources. Preserve author approval for declarations and final submission actions.
