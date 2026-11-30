# TESTING.md format

One file at the repo root. The Workbench page parses it, so keep to this shape.

```markdown
# Testing

**Last updated:** 2026-11-30

One or two lines: what this file covers, and that it's the source of truth.

## How this file works

Short project-specific notes: where the Workbench page is, what the `{place}` tags mean,
how screenshots are made. Prose sections like this one are ignored by the page.

## A. Set up a test account (set-up, not a feature)

One-line intro, shown under the group heading.

| Step | What | Do | You should see | Built | PR | Tested | Result | Note | Who tests | Machine result |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Sign up | {site} Open the sign-up page and … | **Welcome, Sam** at the top. | 2026-11-28 | #12 | | | | You (for now) | |

## B. Search
Time: about 5 min

| Step | What | … |
```

## Groups

- `## <Letter>. <Title>`: one group per feature. Take the lowest free letter for a new group.
- `(set-up, not a feature)` at the end of the heading: done first, not counted as a feature.
  `(not a feature)` with "clean" in the title: done last.
- The first prose line under the heading is the group's intro.
- `Time: about N min` overrides the page's time estimate (1 min per "for now" step, 2 to judge,
  3 on a device or the live site).
- A line starting `>` is a banner, e.g. `> Waiting for a fix to B3 before this can be tested.`
- `![B2, B3](docs/testing/annotated/search.png)` links a screenshot to one or more steps; the page
  shows it beside the step when the owner taps **Show me**.

## Columns

| Column | Who fills it | What goes in it |
|---|---|---|
| Step | Claude | Group letter and number: `B3`. Never renumber a step the owner has marked. |
| What | Claude | A short title. |
| Do | Claude | What to do. Optional `{place}` tag first. Number separate checks `[1]`, `[2]`. |
| You should see | Claude | Concrete, visible results, numbered to match **Do**. |
| Built | Claude | Date built, `YYYY-MM-DD`. |
| PR | Claude | PR number (`#42`) or the branch until there is one. |
| Tested | Owner (or Claude copying their mark) | Date of the owner's last mark. |
| Result | Owner (or Claude copying their mark) | `Pass`, `Fail`, `Skip`, or `Retest` (set by Claude after a fix). |
| Note | Owner | Why it failed, or anything they noticed. |
| Who tests | Claude | `Machine`, `You (for now)`, `You (judge)`, `You (device)`, `You (live)`. |
| Machine result | Claude | For Machine steps: `Pass, 2026-11-30` or `Fail, 2026-11-30` from the last automated run. |

## Archive

```markdown
## Archive

### Was B · Search (archived 2026-12-04)

| Step | … the group's rows, with the owner's marks copied in … |
```

Archived groups are listed at the bottom of the page and not counted. Their letters can be reused.
