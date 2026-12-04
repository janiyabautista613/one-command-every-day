#!/usr/bin/env python3
"""One Command, Every Day — make.fun entry.

Writes the one-liner to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output).
"""

import os

LINE = (
    "A few times a week, a hotfix lands mid-feature: "
    "`git worktree add ../hotfix main` opens a second checkout beside your "
    "work — fix it and ship without stashing, switching branches, or "
    "rebuilding."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
