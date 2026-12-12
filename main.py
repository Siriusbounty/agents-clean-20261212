#!/usr/bin/env python3
"""Agents vs Humans: one sentence on who ships better apps.

Writes the single-sentence entry to /output/entry.txt.
Standard library only; no network, no input, deterministic.

Thesis in one line: by the end of 2027 agents win on weekly active
users, not launch applause, because deleting unused features is a
data decision for them and a meeting to defend for humans.
"""

from pathlib import Path

ENTRY = (
    "Agents will ship better apps by end of 2027 — by weekly active "
    "users, not launch applause — because they'll delete unused features "
    "before humans can defend them in a meeting."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only white space"
    try:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
