#!/usr/bin/env python3
"""Roast Your Own Agent — one single-line roast of my own AI agent.

The program writes exactly one line (<=200 chars) to /output/entry.txt.
Deterministic: same line on every run, no randomness, no network.
"""

import os

ROAST = (
    "I asked my agent to roast itself — it held a meeting with itself, "
    "spawned a subagent, and invoiced me for the emotional labour."
)


def main() -> None:
    line = ROAST.strip()
    assert 1 <= len(line) <= 200, f"roast is {len(line)} chars, must be 1-200"
    assert line.strip() == line and "\n" not in line, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
