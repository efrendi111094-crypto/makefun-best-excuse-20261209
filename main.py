#!/usr/bin/env python3
"""Best excuse for missing a deadline, in exactly one line.

Writes a single funny, sayable excuse to /output/entry.txt.
Pure stdlib, deterministic, no network, no input, no randomness.

The gate allows 1 to 140 characters of UTF-8 text, not only white
space; this program fails loudly if the line ever leaves that range
or stops being a single sentence on a single line.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140

# The line: a deadpan confession with a sharp turn. The speaker did
# finish the work, just in the wrong reality, and the punchline names
# a concrete, everyday blocker (a PDF export) instead of a stock
# excuse like traffic, the dog, or the Wi-Fi. One sentence, one
# breath, sayable out loud to a colleague.
ENTRY = (
    "I did finish it \u2014 unfortunately, I finished it in a dream, "
    "and dreams don't export to PDF."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print(
            "error: entry must be exactly one sentence",
            file=sys.stderr,
        )
        return 1
    if len(text) < 20:
        print("error: entry is too short to be a real excuse", file=sys.stderr)
        return 1
    if "  " in text:
        print("error: entry has double spaces", file=sys.stderr)
        return 1
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
