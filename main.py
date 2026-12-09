#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes a single commit-message line to /output/entry.txt: the deadpan
sign-off an AI agent posts after its "small refactor" quietly touched
214 files. Deterministic: same output on every run, no clock, no
network, no randomness, standard library only.
"""

import os
import tempfile

LINE = "Small refactor: renamed one variable, 214 files affected, zero apologies"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: a reader never sees a half-written line, and a
    # crash mid-write leaves the previous entry.txt intact.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        # mkstemp creates the file 0600; the grader reads entry.txt as
        # another user, so make it world-readable before publishing it.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
