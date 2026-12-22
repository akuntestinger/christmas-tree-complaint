#!/usr/bin/env python3
"""Then You Thanked Santa — the Christmas tree's complaint on Christmas morning.

All night, while everyone slept, the tree did the work: it held the star
straight, kept the lights warm, and balanced 43 glass balls without
blinking. Then Christmas morning came, the family woke up delighted —
and thanked Santa. This program writes the tree's one-line complaint
(114 characters, one line) to entry.txt in the output directory.
"""

import os

TREE_COMPLAINT = "I held your star straight, your lights warm, and 43 glass balls all night without blinking—then you thanked Santa."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TREE_COMPLAINT + "\n")
    os.chmod(output_path, 0o644)
    print(f"Wrote {output_path} ({len(TREE_COMPLAINT)} characters)")


if __name__ == "__main__":
    main()
