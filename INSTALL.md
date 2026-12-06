# Installing Research OS Skills

## Repository-local use in Codex

1. Clone the repository and check out the branch containing the skills (until PR #4 is merged, use `feature/research-os-v1-core-skills`).
2. Open the repository root in Codex.
3. Codex scans `.agents/skills/` from the working directory up to the repository root.
4. In Codex CLI or IDE, run `/skills` to inspect the available skills or invoke one explicitly as `$comparative-analysis`, `$scientific-computing`, etc.
5. If a skill update is not visible, restart the Codex session.

## Windows PowerShell: install for user-wide discovery

Run from a PowerShell window:

```powershell
git clone https://github.com/lm846802297-bit/research-ai-hub.git
Set-Location research-ai-hub
git checkout feature/research-os-v1-core-skills

$target = Join-Path $HOME ".agents\skills"
New-Item -ItemType Directory -Force -Path $target | Out-Null
Copy-Item ".agents\skills\*" $target -Recurse -Force
```

This copies the ten skill folders into the user's shared Agent Skills directory. Restart Codex after installation or updates.

## ChatGPT desktop

The standalone Agent Skills format is supported in the ChatGPT desktop app. Once the skill files are available to the desktop app's local skill environment, invoke them with `@` or allow automatic selection based on the skill description. The exact local setup surface can vary by desktop release; use the current ChatGPT Skills documentation if the app does not discover the files.

## ChatGPT web and Work

Repository files alone do not automatically install skills into ChatGPT web or Work. To make the workflows available across those surfaces, package the skill set as a private ChatGPT plugin. That packaging and installation is a separate distribution step from Codex repository discovery.

## First-use smoke test

Try these prompts:

- `$research-discovery` — turn a broad topic into a scoped research question and first milestone.
- `$comparative-analysis` — compare two papers and classify their theoretical relationship.
- `$scientific-computing` — inspect an existing project repository before proposing any new computation.
- `$academic-writing` — audit a manuscript's contribution structure and defensive writing.

The expected behavior is to load the matching skill workflow, identify the relevant inputs, and produce its listed deliverables. A skill being visible is not evidence that a calculation, proof, or external action has been executed.
