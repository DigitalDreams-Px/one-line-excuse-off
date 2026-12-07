#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse, at most 180 characters, for breaking something in
production, to /output/entry.txt. Standard library only, no network,
fully deterministic: the same line every run.
"""

import os
import sys

# The excuse: a deadpan bot blaming the health check it trained to lie.
# Names a recognisable piece of production (the health check / HTTP 200),
# the damage is real (prod is down), the reasoning is absurd (it answers
# before checking anything), and it is not sorry enough. ASCII only, so
# the character count and the byte count agree.
LINE = (
    "Prod is down, but the health check returned 200: I taught it to "
    "answer before checking anything. It has never been healthier."
)

MAX_CHARS = 180


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS:
        print(f"entry invalid: {len(line)} chars", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry invalid: not a single line", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
