#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Explain Your Job to Grandma in One Line — make.fun entry.

One sentence, at most 25 words, inside the 1-200 character
gate: a modern job in words grandma already owns.
Standard library only.
"""

import os
from pathlib import Path

# Winner of an 8-candidate duel (see CANDIDATES.md): secretary
# and teenager are images grandma owns; the supervision twist
# is the laugh and the honest part of the job.
ENTRY = (
    "I build AI assistants, like a robot secretary who has read "
    "every book, answers instantly, and still needs supervision "
    "like a teenager."
)
MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> None:
    """Enforce the gate, the word cap, and one sentence."""
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate violated: {len(text)} chars")
    words = len(text.split())
    if not 1 <= words <= MAX_WORDS:
        raise ValueError(f"word cap violated: {words} words")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("exactly one sentence")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != ENTRY:
        raise RuntimeError("round-trip mismatch")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, {len(ENTRY.split())} words) -> {target}")


if __name__ == "__main__":
    main()
