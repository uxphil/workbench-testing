# Engineering lessons

## Project at a glance

- **What it is:** a public Claude skill that packages Phil's way of testing what Claude builds: one `TESTING.md`, who-tests tags, a fix loop, and an optional Workbench page.
- **Stack:** Markdown (the skill), one self-contained HTML page (the Workbench), a small Python script (`upgrade.py`, standard library only).
- **Structure:** `skills/workbench-testing/` is the skill (instructions, references, assets); `.claude-plugin/` makes the repo installable as a Claude Code plugin; `examples/demo/` is the example plan built into a page.

## 2026-11-30 — Packaging a personal workflow as a shareable skill

**What we did:** Took the test approach used across Phil's projects (Hackday, Winton, SaidStore, Side by Side) and wrote it up as a standalone skill, with a de-personalised copy of the Workbench page.

**Why:** The method (who-tests tags, the built-vs-tested gap, the fix-and-retest loop) is useful to anyone who builds with Claude without writing code. Phil's own copy is tied to his paths, his name and his other repos, so it can't be shared as it is.

**How it works:** `SKILL.md` holds only the rules and points to three reference files that Claude reads when it needs the detail (`skills/workbench-testing/SKILL.md`). The page template's personal bits became settings: the tester's name is `PROJECT.owner`, used in every prompt the page writes (`skills/workbench-testing/assets/workbench/template.html`, search `OWNER`).

**Alternatives weighed:** One long skill file (simpler, but Claude loads all of it every time); publishing Phil's template unchanged (no work, but full of his details and links to private repos). Splitting rules from reference keeps the skill light; settings keep one template for everyone.

**Concepts to learn:**
- *Progressive disclosure:* a skill's short description is always visible to Claude; the body loads only when it's relevant, and reference files only when Claude opens them. Small entry points keep the cost low.
- *Plugin marketplace:* a repo with `.claude-plugin/marketplace.json` can be added to Claude Code with `/plugin marketplace add owner/repo`, then installed by name.

**Where to look:** `skills/workbench-testing/SKILL.md`, `skills/workbench-testing/references/`, `.claude-plugin/`.
