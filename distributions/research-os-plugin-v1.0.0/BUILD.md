# Research OS ChatGPT Plugin — v1.0.0

## Release record

- Plugin name: `research-os`
- Display name: Research OS
- Version: `1.0.0`
- Distribution: private ChatGPT workspace plugin
- Created: 2026-12-07
- Canonical source repository: `lm846802297-bit/research-ai-hub`
- Canonical source commit: `a364f3587a5db4a4f80c0043d55de4722787abab`
- Package archive SHA-256: `3e59b4c55ca3e96b6209e328039d543786ef5b42245a72d936d4a5e0c3fe1e6d`

## Included skills

1. research-discovery
2. literature-review
3. comparative-analysis
4. originality-assessment
5. theoretical-development
6. proof-verification
7. scientific-computing
8. physics-validation
9. academic-writing
10. journal-publication

## Package design

This is a skills-only plugin. It does not declare an MCP server, remote endpoint, or external integration. The portable skill files are concise plugin-distribution copies derived from the canonical Agent Skills in `.agents/skills/`. The GitHub repository remains the source of truth; update it first, review the change, then rebuild the plugin package.

The plugin service normalized publisher metadata to the authenticated workspace identity when saving the plugin. The plugin is private to the user's workspace; no public listing was created.

## Verification

- Root manifest parsed as JSON.
- Manifest uses Agent Plugins schema 1.0.0.
- Display name, category, semantic version, and three default prompts were validated before packaging.
- Subtitle length: 30 characters (limit: 30).
- Ten skill directories were included, each with a `SKILL.md` and `agents/openai.yaml`.
- The saved plugin file inventory was retrieved after creation.
- All ten saved skill files were re-read from the plugin and their YAML frontmatter names/descriptions checked.
- No missing plugin files were reported.

## SHA-256 — plugin source files

| File | SHA-256 |
|---|---|
| `plugin.json` | `d0358843c3f61e1fa5d67d30e8ec87622d06c167130425b307c197da2f9b57fd` |
| `skills/research-discovery/SKILL.md` | `35488722ca2ce119647e08ff42f184a0fb5743dd1b333f711a896fac96982a92` |
| `skills/literature-review/SKILL.md` | `cff766d5ba5ad2211cd92558031b9586e83dac2cd4afb82fb13cb58635c7b42c` |
| `skills/comparative-analysis/SKILL.md` | `474b3c3f9a880726bdba47a73ccc6c98f65a889496b6ec45ec7f7932bd9f42d5` |
| `skills/originality-assessment/SKILL.md` | `b0c2ee28f6437b43e2a646575b0e763f7c9a6401088434e9d7ad461009ca9f81` |
| `skills/theoretical-development/SKILL.md` | `bef3123507e12a6574f9460da5c553ce0b324ea1d26d2dcea6299c518900a938` |
| `skills/proof-verification/SKILL.md` | `a0b936f43781b67be60f8658d9af766c2c1cee70219a586bbe93359d42ed512e` |
| `skills/scientific-computing/SKILL.md` | `22069ee8f396a351e1b099fe74ec80fd012f0374e5b175447ce736b916c77ae5` |
| `skills/physics-validation/SKILL.md` | `0ad259b391565d021e3fbaf58e68e7b6356f8e450e3cd7afed47b6bb44afa0c2` |
| `skills/academic-writing/SKILL.md` | `0094e107343a468c7735d906ee34c86b1f3a0481fd824d7ca7c9e53600ee11c9` |
| `skills/journal-publication/SKILL.md` | `e8a260de19c1cc6bd407d7f42e495bff4c7e8681b5ec9219b8cd32c6b13630b4` |

## Scope of verification

The saved plugin inventory and skill frontmatter were verified. This establishes that the private plugin package was created and its ten skill files were saved. It does not by itself establish that every ChatGPT surface has refreshed the plugin or that every skill has been exercised end-to-end in a live conversation.
