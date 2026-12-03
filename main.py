#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Offline, no network, no files read outside this repo.
"""

import os

ENTRY = "I have 38 tabs open because closing one means admitting I'll never read it."


def main() -> None:
    # Gate self-check: exactly one sentence, 1-200 chars, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert text and not text.isspace()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
