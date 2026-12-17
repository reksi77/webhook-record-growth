#!/usr/bin/env python3
"""Print a three-word production outage alert and save it to /output/entry.txt.

The alert is three words; the parenthetical carries the escalation and the
twist: the retry storm produced 14,000 duplicate invoices, and finance
reported the accident as record growth.
"""

import os

ENTRY = "Webhook duplicated invoices (14,000 copies; finance reported record growth)"


def validate(text: str) -> None:
    """Enforce the bounty form: 1-140 chars, exactly three words up front."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    head, sep, _ = text.partition("(")
    if not sep:
        raise ValueError("entry needs a parenthetical reason")
    words = head.split()
    if len(words) != 3:
        raise ValueError(f"alert must be exactly three words, got {len(words)}")
    if not text.endswith(")"):
        raise ValueError("parenthetical reason must close the entry")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
