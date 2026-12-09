#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Friday 5 PM Hotfix'.

Writes one git commit subject to /output/entry.txt. The gate allows
1-100 characters of UTF-8 text; the judge brief asks for a genuine
Friday 5 PM production hotfix line that names what broke and that it
is fixed, in the fewest hard words, plausible in a real shared
history, with wit drawn from the hour itself and no filler.

Final line (79 characters):
  "fix(auth): Friday deploy logged everyone out; restored, leaving
   voluntary again"

Why this line: conventional-commit prefix, a specific breakage
(everyone logged out by the Friday deploy), the fix stated in one
word ("restored"), and the sting comes from the hour -- at 5 PM on
Friday people were leaving anyway, so the hotfix makes leaving
voluntary again. Deterministic, stdlib only, no network, no secrets.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "fix(auth): Friday deploy logged everyone out; restored, "
    "leaving voluntary again"
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 100:
        raise SystemExit(f"entry length {len(text)} outside the 1-100 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
