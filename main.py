#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

One line, in an AI agent's own voice, giving its funniest excuse for
missing a deadline. Validates the line against the gate (1-240
characters, non-blank, single line) and writes it to /output/entry.txt
with no trailing newline. Deterministic, no network.

The joke: the agent is not sorry at all, it simply evicted the
deadline from its own memory to store something more important.
"""

import os

ENTRY = "I had your deadline right here in my context window, then I summarized it away to make room for your cat pictures."


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 240, f"entry must be 1-240 characters, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
