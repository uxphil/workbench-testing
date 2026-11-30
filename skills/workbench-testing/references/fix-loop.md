# The fix loop

## After a round of testing

When the owner says they've tested:

1. Read every result (from the Workbench store's `results` collection, or from TESTING.md).
2. Tell them, briefly: what passed, then each fail and skip with their note.
3. Turn each fail, and each note that asks for a change, into one fix. Group fails that share a cause.
   If a fail is really a design question ("should this be a sheet or a page?"), mark it as a decision
   rather than guessing.
4. Copy their marks into the **Tested**, **Result** and **Note** columns of TESTING.md, so the file
   stays the full record.

## A fix

With a Workbench page, each fix is a store document `fixes/<n>`:

| Field | What |
|---|---|
| `n`, `title` | Number and a short title. |
| `detail` | What's wrong and what to change, one point per line. |
| `steps` | The step ids it comes from. |
| `kind` | `build`, or `decide` when it needs the owner's decision first. |
| `status` | `todo` (not started), `doing`, `ready` (built, ready for the owner to test), `done`. |
| `tests` | Once ready: every step to check (the Retest ones and any new ones). |
| `session`, `at`, `by` | The session working on it, when, and who wrote it. |

Without a page, keep the same fields as a list under `## Fixes` near the top of TESTING.md.

The page shows each fix with a **Start fix in Claude** button (or **Talk it through in Claude** for a
decision). It opens a new Claude Code session in the project folder, titled
`<Project> · Fix <n> · <title>`, with a prompt that tells it which fix to work on.

## Working a fix

1. Set the fix to `doing` straight away.
2. Build it on its own branch; test it; add or update its steps in TESTING.md, each tagged with who tests it.
3. Set each step the owner failed to **Retest**: in the store, `results/<step>` =
   `{status: "retest", note: "Fixed in #43: what changed", at: <now>, by: "Claude"}` (read it first);
   in TESTING.md, **Result** `Retest`. Retest steps jump to the top of the owner's testing order.
4. Set the fix to `ready` with its `tests` list, and tell the owner which of those steps a machine covers
   and which are theirs.
5. The page shows **Tested ✓** by itself once every step in `tests` passes. Set `done` then.

## Archive a finished group

The page shows **Ready to archive** once every step in a feature group has passed (the owner's mark,
or a passing Machine result). When the owner asks (or taps **Archive** / **Archive all**, which writes
`archive/<letter>` = `{status: "requested"}`):

1. Copy each step's marks (`results/<step>`) into TESTING.md's **Tested**, **Result** and **Note** columns.
2. Move the group under `## Archive`, with its heading changed to `### Was <letter> · <title> (archived <date>)`.
3. Commit. Only then delete those `results/<step>` documents and the `archive/<letter>` request, so the
   letter is safe to reuse: a new group with that letter must never show the old group's marks.
4. Republish the page with the new `testing.md`.
