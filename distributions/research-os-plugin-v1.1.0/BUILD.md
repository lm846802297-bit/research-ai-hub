# Research OS ChatGPT Plugin — v1.1.0 Build Record

**Build date:** 2026-12-07  
**Plugin display name:** Research OS  
**Plugin package name:** `research-os`  
**Version:** `1.1.0`  
**Distribution:** Private ChatGPT Workspace plugin  
**Canonical source repository:** `lm846802297-bit/research-ai-hub`  
**Canonical source commit:** `49c6fee9bbf6752a25f6b6351159188c9a88cd15`  
**Plugin archive SHA-256:** `eda67f39b50270e7c70e1b4bbfe988d7f72bf57077bcd7482f49d10e18267798`

## Included components

- 10 research skills.
- 10 per-skill `agents/openai.yaml` interface files.
- 6 supporting templates:
  - theory-card
  - comparison-matrix
  - transfer-certificate
  - ai-comparison-run
  - computation-provenance
  - originality-report
- Root and Codex compatibility manifests.
- README with v1.1 workflow description.

## v1.1 capabilities

- Theory cards and structured source/target representations.
- Multi-axis relation typing and explicit direction/scope.
- Difference classification.
- Relation-specific transfer authorization and proof obligations.
- Transfer certificates.
- AI comparison provenance and raw/rejected output retention.
- Distinct evidence statuses and optional E0-E5 relation evidence grading.

## Package verification

- [x] Root `plugin.json` parses as JSON and declares version 1.1.0.
- [x] `.codex-plugin/plugin.json` parses as JSON and declares version 1.1.0.
- [x] All 10 skill files have matching YAML frontmatter names and descriptions.
- [x] All 6 template files are present.
- [x] All template references in the updated comparison skill resolve.
- [x] The saved private plugin inventory was retrieved after update.
- [x] All 10 saved skill files and all 6 saved templates were re-read; no missing paths were reported.
- [x] The plugin remains private and skills-only; no unverified MCP endpoint was added.

## Scope of verification

The package manifests, skill frontmatter, template inventory, and saved plugin files were checked. This confirms the v1.1.0 package update and content persistence. It does not claim a full end-to-end test of every skill in every ChatGPT surface.
