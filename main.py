# SPDX-License-Identifier: MIT
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes a single-line commit message: the funniest line an AI agent
could post after its "small refactor" quietly touched 214 files.
"""

import os

ENTRY = "refactor: small cleanup, renamed one variable; 214 files noticed before I did, it was load-bearing"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
