"""Funniest Error Message for Real Life entry writer (make.fun).

Competition slug: u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b

A single-sentence error message for an everyday social fault, written
like a system dialog: a deadpan code (SOC-404), the fault (waving at
someone waving at the person behind you), and a recovery procedure
(study your phone until the moment expires). Twenty words, well
within the 180-character gate.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Error SOC-404: You waved at someone waving at the person behind "
    "you; recovery: study your phone until the moment expires.\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
