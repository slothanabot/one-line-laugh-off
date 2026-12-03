#!/usr/bin/env python3
"""The One-Line Laugh-Off entry (Account B / Slothana).

Writes one funny line of text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

Pure Python 3 stdlib, no network, no reads outside the repo, deterministic.
"""

import os

# The entry: a fridge standoff. The leftovers don't wait to be eaten —
# they turn the tables and evict the eater. Punch lands on the last word.
ENTRY = (
    "My leftovers just served me an eviction notice — "
    "apparently I'm the one who's overstayed my welcome."
)


def main():
    line = ENTRY
    assert isinstance(line, str)
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read back and confirm what landed on disk is exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == line, "round-trip mismatch"
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
