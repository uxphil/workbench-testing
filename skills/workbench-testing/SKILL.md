---
name: workbench-testing
description: A hands-on test loop for people who build software with Claude but don't write the code themselves. Claude keeps one TESTING.md with a step for everything it builds, tags each step with who has to test it (an automated test, or a person to judge, or a person on the real device), shows what's built but not yet tested, turns fails into a fix list, and marks fixed steps for retest. Optional Workbench page where the owner marks Pass, Fail or Skip. Use when setting up testing for a project, building or changing anything the owner can try, when the owner says they've tested, asks what's left to test, or mentions their Workbench or TESTING.md.
---

# Workbench testing

A test loop for a project where one person (the **owner**: a product person, designer or founder)
decides what gets built and checks it, and Claude builds it. The owner can follow code but doesn't
write it. The loop makes sure that everything Claude builds has a written test step, that the owner
can see at a glance what's built but untested, and that fails come back as fixes rather than getting lost
in chat.

```
build ──► add steps to TESTING.md ──► owner tests (Pass / Fail / Skip + note)
  ▲                                              │
  └── retest ◄── fix ◄── fix list ◄──────────────┘          all passed ──► archive the group
```

## The rules

1. **TESTING.md is the only place test steps are written.** One file at the repo root. Each feature is
   a lettered group (`## C. Search`); each step is a table row (`C1`, `C2`…). Format:
   [references/testing-md.md](references/testing-md.md). If the file is missing, create it from
   [assets/TESTING.example.md](assets/TESTING.example.md).
2. **Every change the owner can try gets steps, in the same piece of work.** What to do, what they
   should see, the date it was built and the branch or PR. If a change alters a step that already
   passed, reset that step to untested and say why.
3. **Never mark the owner's results.** Pass, Fail and Skip are theirs. Claude records only what it
   ran itself, in the **Machine result** column.
4. **Say who tests every step.** One tag per step:
   - `Machine`: an automated test (unit test, browser test, UI test in a simulator) covers the whole
     step. Record its last result and date. The owner doesn't need to do it.
   - `You (for now)`: a machine could test it, but no automated test exists yet.
   - `You (judge)`: a machine can do the steps, but a person has to judge the result (look and feel,
     quality of writing, live web results).
   - `You (device)`: needs the real phone or device, real data or a real person (microphone, notifications).
   - `You (live)`: needs the live site or service.

   When you finish building, say in your summary which steps a machine now covers and which still need
   the owner. Prefer the platform's own test tools over adding new dependencies.
5. **Say where each step happens** when a project has more than one place (an admin tool and a public
   site, an app and a terminal): start the **Do** cell with `{admin}`, `{site}`, or `{admin+site}` for
   both, in order.
6. **Call out the gap.** At the start of work in a project, and whenever you finish a feature, read the
   results and tell the owner in a line or two: how many built steps they haven't tested, the oldest
   untested one and its build date, and any fails still open. If several steps have waited more than a
   week, or a fail is unfixed, flag it before starting new work.
7. **Every round of testing ends with a fix list.** When the owner says they've tested, read the results,
   list the fails and skips with their notes, and turn each fail (and each note asking for a change) into
   a fix. Ask the owner when a fail is really a design question. Then build fixes and set their steps to
   **Retest**. Details: [references/fix-loop.md](references/fix-loop.md).
8. **Archive groups that have fully passed**, when the owner asks, so the plan only shows live work.

## Two ways to run it

- **Markdown only.** Works anywhere. The owner writes their result in the **Tested**, **Result** and
  **Note** columns of TESTING.md (or tells Claude in chat, and Claude copies it in). Fixes are a
  `## Fixes` list at the top of the file.
- **With a Workbench page.** A single HTML page that reads TESTING.md and lets the owner mark steps,
  read the status, work through steps one at a time, and start a new Claude session for each fix. On
  claude.ai it's a private Artifact with a built-in store, so marks sync and Claude reads them back
  with the `ArtifactData` tool. Opened anywhere else, it keeps marks in the browser only. Set-up and
  store shape: [references/workbench-page.md](references/workbench-page.md).

Ask the owner which they want the first time. Default to Markdown only when Artifacts aren't available.

## Writing good steps

- One thing to check per step. If a step has several checks, number them `[1]`, `[2]` in both **Do** and
  **You should see**, so the owner can fail one part and say which.
- Write **You should see** as concrete, visible facts: the label, the number, the colour, the message.
  Never "it works".
- Use made-up data in examples and screenshots, never real people's details.
- Put set-up first (a group whose heading ends `(set-up, not a feature)`) and clean-up last (a
  `(not a feature)` group with "clean" in its title).
- If a group's time estimate is wrong, add `Time: about N min` under its heading.
