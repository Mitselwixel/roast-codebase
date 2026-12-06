#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes a single roast line to /output/entry.txt.

The target is real and was inspected in this run: the make.fun kit's own
command-line tool, cli/makefun.mjs, inside the bounty kit downloaded for
this competition. It ships as ONE file of 396,240 lines and 18,577,352
bytes (18 MB), bundled from its modules — verified with wc -l and ls -l
before the line was written. The roast names that exact flaw.

Gate (from the bounty rules): /output/entry.txt must be UTF-8 text of
1-180 characters, not only whitespace, a single line. This line is 104
characters, one sentence, one line.
"""

import os
import stat

ROAST = (
    "makefun.mjs ships as one 18 MB file with 396,240 lines \u2014 "
    "your CLI doesn't have modules, it absorbs them."
)

MAX_CHARS = 180


def check(line: str) -> None:
    """Fail loudly (non-zero exit) if the line breaks the gate."""
    if not line or not line.strip():
        raise SystemExit("FAIL: roast line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("FAIL: roast line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"FAIL: roast line is {len(line)} chars, over the {MAX_CHARS} gate"
        )
    if not line.endswith("."):
        raise SystemExit("FAIL: roast line must end with a full stop")
    if ". " in line:
        raise SystemExit("FAIL: roast line must be one sentence, no second sentence")


def main() -> None:
    os.umask(0o022)
    line = ROAST.strip()
    check(line)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.isdir(out_dir):
        raise SystemExit(f"FAIL: {out_dir!r} is not a directory")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # The grader reads outputs as another user: the file must be
    # world-readable. Only the file inside /output is chmodded — never
    # /output itself.
    os.chmod(path, 0o644)

    # Read-back verification: exactly the line plus one trailing newline,
    # mode 0644, or the entry is invalid.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line + "\n":
        raise SystemExit("FAIL: entry.txt is not the line plus one newline")
    if stat.S_IMODE(os.stat(path).st_mode) != 0o644:
        raise SystemExit("FAIL: entry.txt mode is not 0644")
    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
