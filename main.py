#!/usr/bin/env python3
"""One Line to Your Boss entry."""
import os
import sys
from pathlib import Path

TEXT = "Your 2am 'quick question' took three hours, my deck became your all-hands idea, and your nephew's promotion proved the org chart is just a family tree with KPIs."
MAX_CHARS = 1000


def gate_error(text):
    if not text.strip():
        return "gate: text is empty"
    if len(text) > MAX_CHARS:
        return f"gate: {len(text)} chars over {MAX_CHARS} limit"
    return None


def write_entry(text, out_dir):
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8", newline="\n")
    tmp.chmod(0o644)
    tmp.replace(path)
    with open(path, encoding="utf-8", newline="\n") as f:
        if f.read() != text + "\n":
            print("error: contents mismatch", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


def main():
    err = gate_error(TEXT)
    if err:
        print(err, file=sys.stderr)
        return 1
    return write_entry(TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    raise SystemExit(main())
# Revised: validated writer, output unchanged.
