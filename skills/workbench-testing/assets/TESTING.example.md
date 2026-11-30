# Testing

**Last updated:** 2026-11-30

Test steps for everything built in this project that you can try, grouped by feature. **This file is the source of truth** for what has been built and what has been tested.

## How this file works

- Claude adds steps here whenever it builds or changes something you can try, with the date it was built and its pull request.
- You mark each step Pass, Fail or Skip, with a note. Claude never marks your results.
- **Who tests:** `Machine` means an automated test covers the step, so you don't need to do it. `You (for now)` could be automated but isn't yet. `You (judge)` needs a person to judge the result. `You (device)` needs the real phone. `You (live)` needs the live site.
- **Where:** `{site}` is the public site, `{admin}` the admin tool. `{admin+site}` means start in the admin tool, then go to the site.

## A. Sample data (set-up, not a feature)

Load the sample data before anything else.

| Step | What | Do | You should see | Built | PR | Tested | Result | Note | Who tests | Machine result |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Load sample data | {admin} Open **Settings** and press **Load sample data**. | A green **Sample data loaded** message, and **12 recipes** in the header. | 2026-11-24 | #3 |  |  |  | Machine | Pass, 2026-11-30 |

## B. Search recipes

Find a recipe by name or ingredient.

| Step | What | Do | You should see | Built | PR | Tested | Result | Note | Who tests | Machine result |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 | Search by name | {site} Type `soup` in the search box. | [1] Three results, each with **soup** in bold. [2] The count reads **3 recipes**. | 2026-11-26 | #5 | 2026-11-28 | Pass |  | Machine | Pass, 2026-11-30 |
| B2 | Search by ingredient | {site} Type `lentils`. | [1] **Red lentil dal** comes first. [2] Its card says **Matched: lentils**. | 2026-11-26 | #5 | 2026-11-28 | Fail | The dal is second, after a salad that only mentions lentils in the method. | You (for now) |  |
| B3 | No results | {site} Type `zzz`. | A friendly empty state: **No recipes match "zzz"**, with a **Clear search** button. | 2026-11-26 | #5 |  |  |  | You (judge) |  |

## C. Recipe page on the phone
Time: about 6 min

| Step | What | Do | You should see | Built | PR | Tested | Result | Note | Who tests | Machine result |
|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Readable in the kitchen | {site} On your phone, open **Red lentil dal** and leave it for two minutes. | The screen stays on, and the steps are large enough to read at arm's length. | 2026-11-29 | #7 |  |  |  | You (device) |  |
| C2 | Dark mode | {site} Switch the phone to dark mode. | The page turns dark with no white flashes; photos keep their colour. | 2026-11-29 | #7 |  |  |  | You (judge) |  |
