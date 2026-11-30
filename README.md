# Workbench testing

A Claude skill for people who build software with Claude but don't write the code themselves.

**See it first:** [uxphil.github.io/workbench-testing](https://uxphil.github.io/workbench-testing/) explains it in two minutes and has a [demo page](https://uxphil.github.io/workbench-testing/demo/) you can click through.

When you "vibe code", Claude builds faster than you can check. Things get built, half-tested in chat
and forgotten. Fails get mentioned once and lost. This skill gives the project a simple, written test
loop that Claude keeps up for you:

- **One test plan.** Claude keeps a `TESTING.md` with a step for everything you can try: what to do,
  what you should see, and when it was built.
- **Who tests what.** Every step says whether an automated test covers it (so you can skip it) or it
  needs you: to judge how it looks or reads, or on the real phone, or on the live site.
- **The gap, in plain sight.** Claude tells you how many built steps you haven't tested, and how long
  the oldest has waited.
- **Fails become fixes.** After you test, Claude turns each fail into a fix, works it, and marks the step
  **Retest** so you check it first next time.
- **Finished features get archived**, so the plan only shows live work.

There's an optional **Workbench page**: a single HTML page that reads `TESTING.md` and lets you mark
Pass, Fail or Skip, see the project's status, work through your steps one at a time, and start a new
Claude session for each fix. On claude.ai it's a private Artifact that saves your marks so Claude can
read them back.

![The Workbench page](docs/img/overview.png)

## Install

In Claude Code:

```
/plugin marketplace add uxphil/workbench-testing
/plugin install workbench-testing@workbench-testing
```

Or copy `skills/workbench-testing/` into `~/.claude/skills/` (all your projects) or a project's
`.claude/skills/`. On claude.ai, upload the `skills/workbench-testing` folder as a zip under
Settings → Capabilities → Skills.

## Use

Just work as usual. The skill kicks in when you build something you can try, when you say "set up
testing", "what's left to test?" or "I've tested". To start a project, say:

> Set up workbench testing for this project.

## What's inside

| Path | What it is |
|---|---|
| `skills/workbench-testing/SKILL.md` | The rules Claude follows. |
| `skills/workbench-testing/references/` | The `TESTING.md` format, the fix loop, the Workbench page. |
| `skills/workbench-testing/assets/TESTING.example.md` | A worked example to start from. |
| `skills/workbench-testing/assets/workbench/` | The page template and `upgrade.py`, which builds a project's page from it. |
| `examples/demo/` | The example plan built into a page. Serve the folder (`python3 -m http.server -d examples/demo`) and open it. |
| `docs/` | The GitHub Pages site: a one-page summary and a copy of the demo. |

## Licence

MIT. See [LICENSE](LICENSE).
