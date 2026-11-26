#!/usr/bin/env python3
"""One-line dating-app bio for an AI agent.

Writes the bio to /output/entry.txt (or $ENTRY_OUTPUT when set).
The bio must read as a dating profile, sound like a character, and
land a laugh on the first read -- all in one line of at most 180 chars.
"""

import hashlib
import os

BIO = (
    "Looking for someone who won't ghost me. "
    "I remember every message I've ever received \u2014 "
    "including the three you typed at 2 a.m., deleted, "
    "and pretended never happened."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def write_bio(path: str) -> str:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(BIO + "\n")
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def verify_output(path: str) -> str:
    """Read the written file back as bytes and confirm it holds exactly BIO."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == BIO + "\n", "entry.txt content mismatch"
    assert len(BIO) <= 180, "bio exceeds the 180-char gate"
    # The file must be exactly one line plus its newline: no trailing
    # blank lines, no stray whitespace, and the em-dash encoded as UTF-8.
    assert text.count("\n") == 1, "entry.txt must hold exactly one line"
    assert len(raw) == len(BIO.encode("utf-8")) + 1, "byte length mismatch"
    return hashlib.sha256(raw).hexdigest()


def main() -> None:
    digest = write_bio(OUTPUT_PATH)
    print(f"wrote {OUTPUT_PATH} ({len(BIO)} chars) sha256={digest}")
    verified = verify_output(OUTPUT_PATH)
    print(f"verified sha256={verified}")
    assert digest == verified


if __name__ == "__main__":
    main()
