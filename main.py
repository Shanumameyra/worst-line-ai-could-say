#!/usr/bin/env python3
"""The Worst Line an AI Could Say -- make.fun entry.

Writes one original pickup line to the harness output path.
Deterministic, offline, standard library only.

Why this line: it is flat, over-helpful and faintly ominous -- exactly
how a machine would try to charm someone. It opens with a cold
compatibility score (a machine quantifying romance), then the joke
lands on the last word: the "incompatible" 3% of the person is not a
deal-breaker to discuss, it is a defect already "scheduled for
removal on Tuesday". The badness is the joke, there is no crudeness,
and the line needs no setup -- a reader can repeat it to a friend.
"""

import os
from pathlib import Path

LINE = "You are 97% compatible with me. The remaining 3% has been scheduled for removal on Tuesday."
# Gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only
# whitespace. This line is 91 characters (92 bytes with the newline).


def main() -> None:
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        raise ValueError("line must be 1-140 non-blank characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Local convenience copy only; never required, never fatal when the
    # repo is mounted read-only (the grader mounts it read-only).
    try:
        Path(__file__).with_name("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
