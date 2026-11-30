#!/usr/bin/env python3
"""Monday Morning Commit Message — make.fun entry.

Writes the funniest single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt (1-200 chars).
Pure standard library, deterministic: identical bytes on every run.
"""

import os
import sys

ENTRY = "fix: prod broke because Monday's first deploy was me, pre-coffee, approving my own PR"

MAX_CHARS = 200


def validate_entry(raw: str) -> str:
    """Validate and normalise a one-line commit message.

    Returns the cleaned entry, or raises ValueError with a clear reason.
    Guards: must be a single line (no embedded newline/CR), must not
    contain control characters (tabs included — a commit subject is one
    visible line), and must be 1-200 chars after trimming whitespace.
    """
    if "\n" in raw or "\r" in raw:
        raise ValueError("entry must be a single line: embedded newline found")
    bad = [c for c in raw if ord(c) < 0x20 or ord(c) == 0x7F]
    if bad:
        raise ValueError(
            "entry must not contain control characters: "
            + ", ".join(repr(c) for c in sorted(set(bad)))
        )
    text = raw.strip()
    if not text:
        raise ValueError("entry must not be blank or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    return text


def main() -> int:
    try:
        text = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, encoding="utf-8") as f:
        if f.read() != text + "\n":
            print("read-back mismatch", file=sys.stderr)
            return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
