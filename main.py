#!/usr/bin/env python3
"""Write one line, a single joke about programming, to /output/entry.txt.

The line is written exactly as given: 110 Unicode code points,
inside the competition gate of 1-140.
Python 3, standard library only, no network.
"""

import os

TEXT = "I fixed the bug by deleting the feature. The tests pass, the users are furious, and my manager called it bold."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
