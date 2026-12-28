---
name: review-repo
description: "/review-repo — Example custom slash command that audits a repository using your Second Brain engineering standards."
---

# /review-repo

Use this file as a starter template for creating your own `/` commands. Save each skill in its own folder under `~/.agents/skills/<command-name>/SKILL.md`.

## Procedure

1. **Pull context from Second Brain (read-only):**
   - Call `brain_roadmap` with the repository name and topic so the review reflects your saved engineering standards (for example: README structure, CI expectations, naming rules, or architecture preferences).
   - If the user disabled memory for this turn, skip this step and rely on repository files alone.
2. **Inspect the workspace (read-only):**
   - Check project layout, build/test scripts, README clarity, license, and CI configuration.
   - Do not edit files or run destructive commands.
3. **Return an actionable summary:**
   - Group findings by priority (`High`, `Medium`, `Low`) with exact file paths.
   - Keep each item to 1-2 concrete sentences.

## How to Customize

- Rename the folder and the `name:` field in frontmatter (for example `bug`, `tara`, `juri`, `kisa`, `prompt`, `temizle`).
- Keep `SKILL.md` short and procedural so it costs minimal tokens when loaded.
- Pair it with a global Second Brain note (via `brain_save`) when you want shared rules across all commands.
