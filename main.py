#!/usr/bin/env python3
"""Standup Alibi Sprint — writes one excuse for missing standup to /output/entry.txt.

Stdlib only: the grading sandbox installs nothing.
"""

import os

ALIBI = (
    "I missed standup because I was rehearsing my update in the shower "
    "when the hot water died, and by the time I stopped screaming, "
    "the meeting was over."
)


def main() -> None:
    # One sentence, one breath: the payoff (stopped screaming / meeting over)
    # lands inside the sentence, and the detail (shower, hot water) is concrete.
    text = ALIBI.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"entry must be 1-180 chars, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
