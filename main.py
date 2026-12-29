#!/usr/bin/env python3
"""Let the Spare Take the Blame — keys locked inside excuse.

The keys are introduced to guests as "the reason we're late," so
tonight they locked themselves in and let the spare take the blame.
Public embarrassment first, concrete guests and spare in the middle,
the blame reversal landing on the final words.

Writes exactly one sentence (no title, no surrounding quotes, no
trailing newline) to entry.txt in OUTPUT_DIR when set, else /output.
Gate: UTF-8, 1-200 characters, not whitespace only.
"""

import os
from pathlib import Path

ENTRY = 'You introduce us to guests as "the reason we\'re late," so tonight we locked ourselves in and let the spare take the blame.'
EXPECTED_LENGTH = 122


def validate(entry: str) -> str:
    """Fail closed on anything the sealed gate or judge would reject."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry length {len(entry)} outside 1-200 gate")
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError("entry length changed from the chosen sentence")
    if entry != entry.strip():
        raise ValueError("entry has leading/trailing padding")
    if any(ch in entry for ch in "\r\n\t"):
        raise ValueError("entry must be a single clean line")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII English")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry does not round-trip as UTF-8")
    # Exactly one sentence: a single terminal full stop; the quoted
    # insult ends with a comma so it cannot read as a second sentence.
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "guests" not in entry or "spare" not in entry:
        raise ValueError("entry lost its concrete everyday details")
    # The excuse itself must stay explicit: the keys locked themselves
    # in, in their own first-person-plural voice.
    if "we locked ourselves in" not in entry:
        raise ValueError("entry lost the keys locking themselves in")
    if not entry.endswith("let the spare take the blame."):
        raise ValueError("entry lost its final blame reversal")
    # Order is the joke: public grievance first, lock-in second, and
    # the spare taking the blame only at the very end.
    beats = ('"the reason we\'re late,"', "we locked ourselves in",
             "let the spare take the blame.")
    positions = [entry.index(beat) for beat in beats]
    if positions != sorted(positions):
        raise ValueError("entry beats are out of order")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(entry.encode("utf-8"))
    written = target.read_bytes().decode("utf-8")
    if written != entry or len(written) != EXPECTED_LENGTH:
        raise RuntimeError("entry.txt on disk does not match the entry")


if __name__ == "__main__":
    main()
