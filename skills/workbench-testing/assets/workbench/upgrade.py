#!/usr/bin/env python3
"""Build a Project Workbench page from the shared template, keeping the project's own blocks.

Every Workbench page is the template (template.html) plus four PROJECT blocks:
  TITLE   the <title>, so the page keeps its name
  INTRO   kicker, heading and the one-line lead
  BEFORE  anything shown just above the test plan (often empty)
  CONFIG  the PROJECT settings in the script: repo, links, storage key, wording

Usage:
  python3 upgrade.py PAGE                  # upgrade PAGE in place, keeping its blocks
  python3 upgrade.py PAGE --blocks FILE    # take the blocks from FILE instead (first time)
  python3 upgrade.py PAGE --out OTHER      # write somewhere else

Standard library only.
"""

import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent / "template.html"
HTML_BLOCKS = ("TITLE", "INTRO", "BEFORE")
OPTIONAL = {"BEFORE"}


def blocks_from(text):
    found = {}
    for name in HTML_BLOCKS:
        m = re.search(rf"<!-- PROJECT:{name} -->(.*?)<!-- /PROJECT:{name} -->", text, re.S)
        if m:
            found[name] = m.group(1)
    m = re.search(r"/\* PROJECT:CONFIG \*/(.*?)/\* /PROJECT:CONFIG \*/", text, re.S)
    if m:
        found["CONFIG"] = m.group(1)
    return found


def build(template, blocks):
    out = template
    for name in HTML_BLOCKS:
        if name not in blocks and name not in OPTIONAL:
            raise SystemExit(f"Missing PROJECT:{name} block")
        out = re.sub(rf"(<!-- PROJECT:{name} -->).*?(<!-- /PROJECT:{name} -->)",
                     lambda m: m.group(1) + blocks.get(name, "\n") + m.group(2), out, count=1, flags=re.S)
    if "CONFIG" not in blocks:
        raise SystemExit("Missing PROJECT:CONFIG block")
    out = re.sub(r"(/\* PROJECT:CONFIG \*/).*?(/\* /PROJECT:CONFIG \*/)",
                 lambda m: m.group(1) + blocks["CONFIG"] + m.group(2), out, count=1, flags=re.S)
    return out


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    page = Path(argv[0])
    args = dict(zip(argv[1::2], argv[2::2]))
    source = Path(args["--blocks"]) if "--blocks" in args else page
    blocks = blocks_from(source.read_text())
    out = Path(args.get("--out", page))
    out.write_text(build(TEMPLATE.read_text(), blocks))
    print(f"Wrote {out} with blocks from {source}: {', '.join(sorted(blocks))}")


if __name__ == "__main__":
    main(sys.argv[1:])
