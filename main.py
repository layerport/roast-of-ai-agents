#!/usr/bin/env python3
"""Roast of AI Agents — make.fun entry.

Writes a single-sentence roast of overhyped AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline).
Deterministic: stdlib only, no network, no randomness, no clock.
"""

import os
import stat

# The roast: one line, one sharp turn — the agent does a mountain of
# "autonomous" work, then asks the human the very question it exists to
# answer. The punch lands in the final clause.
ENTRY = (
    "Our AI agent ran 47 tool calls, researched for twenty minutes, "
    "then asked me the one question it was hired to answer."
)

assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
