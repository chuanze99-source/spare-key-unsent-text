#!/usr/bin/env python3
"""One unsent sentence built on a concrete object: the spare key.

Pairing the key with a rehearsed apology makes returning both feel
like one errand, and the joke-tender punchline is the lost nerve.

The grader runs this program and reads /output/entry.txt. For local
testing, set MAKEFUN_OUTPUT_DIR to a writable directory instead.
"""

import os
from pathlib import Path

LINE = "I still have your spare key and the apology I rehearsed in the elevator, so can I bring back both before I lose the nerve again?"


def main() -> None:
    # A single sentence, as the bounty asks: one breath, one question mark.
    assert 1 <= len(LINE) <= 240
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
