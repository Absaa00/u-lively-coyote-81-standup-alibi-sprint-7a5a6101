#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Deterministic, stdlib-only, no network. Writes a single vivid sentence
to /output/entry.txt, within the competition gate of 1-180 UTF-8 chars.
"""

import os

EXCUSE = (
    "I missed standup because my parrot learned my voice, joined the call "
    "as me, and delivered my update so well the team gave me the tricky "
    "ticket while I was still asleep."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text.encode("utf-8")) <= 180, "entry must be 1-180 chars"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
