# research-ai-hub

Subscription-first multi-model research orchestration hub.

## Research execution policy

Follow the mandatory [RESEARCH_COMPUTE_POLICY.md](RESEARCH_COMPUTE_POLICY.md): ordinary GPT chat uses ChatGPT Linux for primary scientific calculations; Codex/Work may use the user's Windows local environment or a GPT-managed cloud computer; GitHub is the canonical source/result archive; GitHub Actions is reserved for independent verification and CI.

## Research OS

This repository contains ten Agent Skills in the standard repository discovery directory [`.agents/skills/`](.agents/skills/). Codex scans this location for project skills. Each skill has a `SKILL.md` with name/description metadata and an optional `agents/openai.yaml` for ChatGPT desktop interface metadata.

- [Operating protocol](protocols/research-os-v1.md)
- [Skill catalog](skills/README.md)
- [Template library](templates/)
- [Repository agent instructions](AGENTS.md)

The ten skills cover discovery, literature review, comparison, originality assessment, theory development, proof verification, scientific computing, physical validation, academic writing, and journal publication.

For ChatGPT web/Work, the private AI Research OS plugin source is maintained under `skills/`; see the [plugin skill catalog](skills/README.md) and [AI Research OS operating protocol](docs/AI_RESEARCH_OS.md). This is a separate cross-surface distribution and does not replace the canonical `.agents/skills/` directory.

The comparison workflow includes structured theory cards, multi-axis relation classification, difference analysis, and transfer authorization. Formal theorem transfer is checked through explicit proof obligations and a transfer certificate.

Use only the relevant modules for each task. Project-specific data, source code, native results, and provenance remain in their owning research repositories.

## Installation

See [INSTALL.md](INSTALL.md) for Windows PowerShell setup, repository-local Codex discovery, and ChatGPT desktop activation. The standalone skill directory is `.agents/skills/`; ChatGPT web and Work require a separate plugin distribution if cross-surface availability is desired.

## Theory comparison and transfer validation

Research OS includes theory cards, multi-axis relation classification, relation-specific transfer authorization, and reusable comparison/transfer certificates. See the [v1.1 absorption audit](audits/research-os-v1.1-absorption-audit.md) for the source comparison and scope of the additions.

## Worked case studies

See [case studies](case-studies/README.md) for source-grounded applications of the theory-comparison and transfer-validation workflow.

## Worked case studies

- [Homogeneous Robin diffusion ↔ quantum Robin Hamiltonian](case-studies/robin-diffusion-quantum-robin/README.md)
- [Nonuniform Robin diffusion ↔ effective Schrödinger operator](case-studies/nonuniform-robin-liouville/README.md)
