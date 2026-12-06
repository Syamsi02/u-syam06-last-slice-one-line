#!/usr/bin/env python3
"""Last Slice, One Line — entry for make.fun bounty
u-adzinsyariif-last-slice-one-line-12be72c5.

Writes one line, in the voice of the last slice of pizza left in
the box that nobody took, to /output/entry.txt. The slice speaks:
its brothers are gone, the crust is cold, and the lid keeps opening
like someone is checking whether it has given up yet.
Pure Python 3 stdlib, no network, no randomness, no timestamps.
"""

import os
from pathlib import Path

ENTRY = (
    "They ate my brothers, left me the cold crust, and now the lid "
    "keeps opening like someone is checking whether I have given up yet."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text == text.strip() and "\n" not in text
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
