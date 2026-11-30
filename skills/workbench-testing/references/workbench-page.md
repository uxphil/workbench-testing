# The Workbench page

A single HTML page that reads TESTING.md and gives the owner one place to see where the project stands
and to test it. Sections, top to bottom: a bar with progress and counts, the testing order, Status,
Fixes, Links, Features (one row per group), the test plan, and archived groups. On a wide screen a side
rail lists the sections; **Start testing** walks through the owner's steps one at a time.

## Files

- [`assets/workbench/template.html`](../assets/workbench/template.html): the shared page.
- [`assets/workbench/upgrade.py`](../assets/workbench/upgrade.py): builds a project's page from the
  template, keeping its four PROJECT blocks. Standard library only.
- [`assets/workbench/blocks.example.html`](../assets/workbench/blocks.example.html): starting blocks
  for a new project.

## Setting one up

1. Copy `blocks.example.html` to the project (say `docs/workbench-blocks.html`) and fill in its four
   blocks: `TITLE`, `INTRO`, `BEFORE` (often empty) and `CONFIG`.
2. Build the page:
   ```bash
   python3 <skill>/assets/workbench/upgrade.py docs/workbench.html --blocks docs/workbench-blocks.html
   ```
   Later upgrades take the blocks from the page itself: `python3 upgrade.py docs/workbench.html`.
3. Publish it as a **private claude.ai Artifact** with the `db` capability, with TESTING.md published
   beside it as `testing.md` (and any screenshots at the paths TESTING.md uses).
4. Record the page's address in TESTING.md and in `CONFIG.workbench`, so fix prompts can link back.
5. Republish to the same address every time (pass its `url`); never start a new artifact per feature.
   Republish `testing.md` whenever TESTING.md changes.

Opened outside claude.ai (or from a local file server) the page still works, but keeps marks in that
browser only and can't show the status or fixes.

## CONFIG

| Key | What it's for |
|---|---|
| `name`, `short` | Project name; short name for session titles. |
| `owner` | Who marks the steps, as named in prompts and the store. Defaults to "the owner". |
| `repo`, `links` | Links section: `[label, address or null, note]`. |
| `storageKey` | The browser's copy of marks. Keep it unchanged once set, so marks carry over. |
| `machine` | What "Machine" means in this project (for tooltips), e.g. "a browser test". |
| `planIntro` | One or two sentences above the test plan. |
| `places` | `{key: {label, url, tone: 1-3}}` for the `{key}` tags in the Do column. |
| `folder` | The project folder on the owner's Mac, for **Start fix in Claude** (`claude://code/new`). |
| `workbench` | This page's own claude.ai address. |
| `source` | Where the page's source lives, shown in the footer. |

## The store

Keep this shape the same in every project, so one Claude run can roll several projects up.

| Document | Fields | Written by |
|---|---|---|
| `project/status` | `text`, `next` (one point per line, shown as bullets), `by`, `at` | Claude keeps it current; the owner can edit it on the page. Read it before writing so you don't overwrite theirs. |
| `results/<step>` | `status` (`pass`, `fail`, `skip`, `retest`), `note`, `at`, `by` | The owner; Claude only ever sets `retest`. |
| `fixes/<n>` | see [fix-loop.md](fix-loop.md) | Claude, and the fix's own session. |
| `archive/<letter>` | `status: "requested"`, `title`, `at`, `by` | The page, when the owner taps Archive. |

Claude reads and writes these with the `ArtifactData` tool, passing the page's `url`.

## Changing the page

Change shared behaviour in `template.html`, then rebuild every project's page with `upgrade.py` and
republish only the page (`index.html`): its `testing.md`, pictures, marks and status stay as they are.
Change a project's own links or wording only in its PROJECT blocks.

The look is a calm sage-and-paper palette with DM Sans and a full dark mode, defined as CSS variables at
the top of the template; change those to restyle every page at once.
