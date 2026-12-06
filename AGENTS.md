# Repository instructions — Research AI Hub

These instructions are mandatory for agents and contributors.

## Research execution architecture

Before orchestrating or performing research computations, read [RESEARCH_COMPUTE_POLICY.md](RESEARCH_COMPUTE_POLICY.md).

- Select primary compute by the actual execution target: ordinary GPT chat uses ChatGPT Linux; Codex/Work may use the user's Windows local environment or an assigned GPT-managed cloud computer.
- GitHub is the canonical versioned archive for source, inputs, run manifests, native outputs, plots, checksums, and validation evidence.
- GitHub Actions is reserved for independent verification, regression tests, and CI. Do not route primary calculations to Actions by default.
- If a task requires an external research backend or specialized toolchain, name it explicitly and record its provenance. Do not describe remote execution as local execution.
- Distinguish orchestration success from actual scientific execution, numerical validation, and physical validation.
- Preserve exact source revisions, input hashes, parameters, environment, outputs, and validation status for every substantive run.
- Never expose or commit API keys, tokens, credentials, private data, or machine-specific secrets.

## Research OS routing

Consult [protocols/research-os-v1.md](protocols/research-os-v1.md) and select the smallest relevant skill sequence from the canonical [`.agents/skills/`](.agents/skills/) directory:

- Discovery: `.agents/skills/research-discovery/SKILL.md`
- Literature review: `.agents/skills/literature-review/SKILL.md`
- Comparative analysis: `.agents/skills/comparative-analysis/SKILL.md`
- Originality assessment: `.agents/skills/originality-assessment/SKILL.md`
- Theory development: `.agents/skills/theoretical-development/SKILL.md`
- Proof verification: `.agents/skills/proof-verification/SKILL.md`
- Scientific computing: `.agents/skills/scientific-computing/SKILL.md`
- Physics validation: `.agents/skills/physics-validation/SKILL.md`
- Academic writing: `.agents/skills/academic-writing/SKILL.md`
- Journal publication: `.agents/skills/journal-publication/SKILL.md`

These skills supplement but do not override RESEARCH_COMPUTE_POLICY.md. Keep project-specific scientific artifacts in their owning repositories and use reviewed pull requests for changes.

## Scientific quality and scope

- Reuse reliable completed results with exact provenance; do not repeat production calculations without a concrete reason.
- Define acceptance criteria before execution and close a stage once they pass.
- Report computed, archived, numerically validated, and physically validated as separate statuses.
- Do not expand a task beyond its original research objective.
- Preserve author approval for substantive changes to scientific claims, declarations, and final submission actions.
