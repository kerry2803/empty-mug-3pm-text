#!/usr/bin/env python3
"""Write the empty-mug 3 PM text entry to entry.txt in the output directory."""
import os

ENTRY = (
    "3:00. At 2:47 you typed 'need coffee' in the group chat while I sat "
    "empty beside you. I read it, Jess. I'm right here. Refill me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY and 1 <= len(written) <= 160
    assert written.count("\n") == 0  # one text message, one line


if __name__ == "__main__":
    main()
