# research-ai-hub
Subscription-first multi-model research orchestration hub

## Research execution policy

Follow the mandatory [RESEARCH_COMPUTE_POLICY.md](RESEARCH_COMPUTE_POLICY.md): ordinary GPT chat uses ChatGPT Linux for primary scientific calculations; Codex/Work may use the user's Windows local environment or a GPT-managed cloud computer; GitHub is the canonical source/result archive; GitHub Actions is reserved for independent verification and CI.

## Research OS

This repository also hosts the reusable Research OS workflows and skills. Start with [the operating protocol](protocols/research-os-v1.md), then use the task-specific skills in [skills/](skills/README.md).

### Initial skills
- [Research discovery](skills/research-discovery/SKILL.md)
- [Comparative analysis](skills/comparative-analysis/SKILL.md)
- [Originality assessment](skills/originality-assessment/SKILL.md)

The first release focuses on discovery, structured comparison, and contribution-boundary assessment. Further theory, proof, computation, validation, writing, and publication skills will be added after these workflows are exercised on real projects.

### Theory, proof, and computing skills

- [Theoretical development](skills/theoretical-development/SKILL.md)
- [Proof verification](skills/proof-verification/SKILL.md)
- [Scientific computing](skills/scientific-computing/SKILL.md)

The current core set now covers discovery, comparison, originality assessment, theory development, proof verification, and reproducible computing. Validation, writing, and publication modules remain subsequent work.


### Validation, writing, and publication skills

- [Physics validation](skills/physics-validation/SKILL.md)
- [Academic writing](skills/academic-writing/SKILL.md)
- [Journal publication](skills/journal-publication/SKILL.md)

The initial Research OS skill set now contains nine modules covering discovery, comparison, originality, theory, proof, computing, physical validation, writing, and publication.
