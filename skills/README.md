# Research OS Skills

The canonical Agent Skills live in [`.agents/skills/`](../.agents/skills/). Codex discovers repository skills from this standard directory. Each skill includes a required `SKILL.md` and optional ChatGPT UI metadata at `agents/openai.yaml`.

## Skill catalog and routing

| Skill | Use when |
|---|---|
| [research-discovery](../.agents/skills/research-discovery/SKILL.md) | Defining and prioritizing a research question |
| [literature-review](../.agents/skills/literature-review/SKILL.md) | Searching, extracting, and synthesizing primary literature |
| [comparative-analysis](../.agents/skills/comparative-analysis/SKILL.md) | Comparing papers, theories, concepts, structures, and licensed inferences |
| [originality-assessment](../.agents/skills/originality-assessment/SKILL.md) | Determining the contribution boundary against prior work |
| [theoretical-development](../.agents/skills/theoretical-development/SKILL.md) | Constructing models, derivations, theorems, and physical mechanisms |
| [proof-verification](../.agents/skills/proof-verification/SKILL.md) | Auditing mathematical arguments, theorem transfers, and Lean formalizations |
| [scientific-computing](../.agents/skills/scientific-computing/SKILL.md) | Executing, validating, and archiving reproducible calculations |
| [physics-validation](../.agents/skills/physics-validation/SKILL.md) | Testing physical consistency and interpretation |
| [academic-writing](../.agents/skills/academic-writing/SKILL.md) | Drafting and auditing a scholarly manuscript |
| [journal-publication](../.agents/skills/journal-publication/SKILL.md) | Selecting journals, preparing submissions, and responding to peer review |

## Template library

- [Theory card](../templates/theory-card.md)
- [Theory comparison matrix](../templates/comparison-matrix.md)
- [Theory-transfer certificate](../templates/transfer-certificate.md)
- [AI comparison run record](../templates/ai-comparison-run.md)
- [Computation provenance](../templates/computation-provenance.md)
- [Originality report](../templates/originality-report.md)

## General rules

- Separate source-grounded facts, analysis, hypotheses, and unresolved questions.
- Cite primary sources for claims about prior work.
- Preserve definitions, assumptions, notation, and scope.
- Do not infer novelty from absence of search results.
- Do not report calculations, proofs, or external actions as completed unless execution evidence exists.
- Save project-specific outputs in the relevant project repository, not in this shared workflow repository.
- Follow the repository's AGENTS.md and RESEARCH_COMPUTE_POLICY.md.
- Chain skills only when the task needs them; do not run the entire catalog for every request.
