"""It Works on My Machine: One Line Excuse.

Writes the one-line excuse entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), validating the 1-200 character gate (newline included).
"""

import os
from pathlib import Path

ENTRY = (
    "It works on my machine — its clock is still set to yesterday, so the "
    "expired coupon passed all 14 tests before the CEO's 9 a.m. demo; "
    "production, rudely, knows what day it is."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    payload = ENTRY + "\n"
    if not 1 <= len(payload) <= 200:
        raise ValueError(f"entry length {len(payload)} outside 1-200 characters")
    if not payload.strip():
        raise ValueError("entry must not be whitespace only")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(payload, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != payload:
        raise ValueError("read-back verification failed: content mismatch")
    if written.count("\n") != 1 or not written.endswith("\n") or "\r" in written:
        raise ValueError("read-back verification failed: expected one line plus newline")
    if not 1 <= len(written) <= 200 or not written.strip():
        raise ValueError(
            f"read-back verification failed: length {len(written)} outside 1-200 gate"
        )


if __name__ == "__main__":
    main()
