# Research OS Skills

Canonical Agent Skills live in .agents/skills/. Codex discovers them from this repository location.

## Project-level entry points

| Skill | Use |
|---|---|
| [problem-driven-research](../.agents/skills/problem-driven-research/SKILL.md) | Turn an unresolved question into a contribution chain, verification plan, and manuscript argument map. |
| [research-controller](../.agents/skills/research-controller/SKILL.md) | Classify tasks, recover prior work, route specialist skills, and close stages. |

## Specialist skills

| Skill | Use |
|---|---|
| [research-discovery](../.agents/skills/research-discovery/SKILL.md) | Define research questions and evidence-backed gaps. |
| [literature-review](../.agents/skills/literature-review/SKILL.md) | Retrieve and synthesize primary literature. |
| [comparative-analysis](../.agents/skills/comparative-analysis/SKILL.md) | Compare theories, structures, and licensed inferences. |
| [originality-assessment](../.agents/skills/originality-assessment/SKILL.md) | Determine contribution boundaries. |
| [theoretical-development](../.agents/skills/theoretical-development/SKILL.md) | Construct models, derivations, theorems, and mechanisms. |
| [proof-verification](../.agents/skills/proof-verification/SKILL.md) | Audit proofs, theorem transfers, and Lean formalizations. |
| [scientific-computing](../.agents/skills/scientific-computing/SKILL.md) | Execute, validate, and archive calculations. |
| [physics-validation](../.agents/skills/physics-validation/SKILL.md) | Test physical consistency and interpretation. |
| [academic-writing](../.agents/skills/academic-writing/SKILL.md) | Draft and audit manuscripts as coherent arguments. |
| [journal-publication](../.agents/skills/journal-publication/SKILL.md) | Select journals, prepare submissions, and respond to peer review. |

## ChatGPT / Work plugin source

The private plugin distribution is maintained under skills/ and is separate from the canonical Agent Skills. Rebuild it from reviewed canonical sources after merge. The high-energy-theory-research specialist skill remains separate.

## Templates
- [Research architecture](../templates/research-architecture.md)
- [Theory card](../templates/theory-card.md)
- [Comparison matrix](../templates/comparison-matrix.md)
- [Transfer certificate](../templates/transfer-certificate.md)
- [AI comparison run](../templates/ai-comparison-run.md)
- [Computation provenance](../templates/computation-provenance.md)
- [Originality report](../templates/originality-report.md)

## General rules
Separate source facts, analysis, hypotheses, and unresolved items. Cite primary sources. Preserve definitions, assumptions, notation, and scope. Do not infer novelty from absent search results. Do not report work as completed without evidence. Keep project-specific outputs in their owning repository. Chain only the skills needed for the question.
