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


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single non-blank line", file=sys.stderr)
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
