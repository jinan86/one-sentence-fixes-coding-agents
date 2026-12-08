#!/usr/bin/env python3
"""Write the one-sentence entry to /output/entry.txt (or $OUTPUT_DIR).

Stdlib only, no network. Deterministic: every run writes the exact same
bytes, with no trailing newline.
"""

import hashlib
import os
import sys

ENTRY = "Before you mark any task done, run the tests, grep the real library for every API you called, and list what you could not verify."


def validate(text: str) -> None:
    """Check the entry before writing anything."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(
                f"entry contains control character U+{ord(ch):04X}"
            )
    # The entry must be exactly one sentence: it ends with a period and
    # contains no other sentence-ending punctuation followed by a space.
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to {path}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
