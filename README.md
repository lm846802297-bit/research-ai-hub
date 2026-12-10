# research-ai-hub

Subscription-first multi-model research orchestration hub.

## Research execution policy

Shared governance, compute, result archival and generated-figure standards are adopted from the central [high-energy-theory-research](https://github.com/lm846802297-bit/high-energy-theory-research) repository at the exact revision and profiles in [standards-lock.yaml](standards-lock.yaml). Research AI Hub owns cross-disciplinary methods, skill routing, model orchestration and method-specific templates. Central updates require a reviewed lock update. Existing project data and results remain in their owning repositories.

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

## Repository responsibilities and reuse

Research AI Hub maintains reusable Research OS skills and general-purpose templates, including [theory cards](templates/theory-card.md), [comparison matrices](templates/comparison-matrix.md), [transfer certificates](templates/transfer-certificate.md), and [computation and validation provenance records](templates/computation-provenance.md). The separate [AI-Assisted Comparative Research project](https://github.com/lm846802297-bit/ai-assisted-comparative-research) maintains its methodology research, benchmark designs and evaluations, and project-specific cases, including the variational-principle and path-space studies. Project-specific extensions to a general template remain with their research project.

The [case-study index](case-studies/README.md) is the entry point for the Robin pilot records maintained here. Original manuscripts, data, and results remain authoritative in their owning research repositories. Link to a case rather than maintaining a second, independently edited case record.

For a fixed experiment or citation, record the source repository, full commit ID, exact file path, and relevant source and input hashes. Record the exact template, prompt, and model versions when they are part of the evidence. A link to a moving branch can help navigation but does not identify a fixed source version. Any snapshot retained for reproducibility must identify its source and be labeled as a snapshot.

## Worked case studies

See the [case-study index](case-studies/README.md) for the current Robin pilots and other source-grounded applications of the theory-comparison and transfer-validation workflow.
