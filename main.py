#!/usr/bin/env python3
"""Write the apology to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line is a module constant and mirrors entry.txt, so every run writes
byte-identical output. 133 ASCII characters, one line.
"""

import os
import sys

APOLOGY = (
    "Removed: offline mode. Added: Offline Mode, included with Premium. "
    "We apologize. These two lines were scheduled three releases apart."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n"
    ) as fh:
        fh.write(APOLOGY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
