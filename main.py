#!/usr/bin/env python3
"""One sentence: the text message you wish you had sent.

The joke: a spare key under the mat stands in for two years of
waiting, and the unsent text finally closes the door, kindly.
"""

import os
from pathlib import Path

# The entry line: one sentence that finally returns the spare key.
LINE = "I kept your spare key under the mat for two years hoping you'd come back for it, but I'm finally texting to say I changed the lock and I hope you're well."
MAX_CHARS = 240


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit is {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
