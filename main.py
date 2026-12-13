#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send - make.fun entry writer.

Validates the entry text, then writes it to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output), mode 0644, via a staging
file whose contents are read back and compared. Stdlib only.
"""
import os
import sys
from pathlib import Path

TEXT = "Your 2am 'quick question' took three hours, my deck became your all-hands idea, and your nephew's promotion proved the org chart is just a family tree with KPIs."
MAX_CHARS = 1000
OUT_NAME = "entry.txt"  # Revised 2026-12-13: validated writer, output unchanged


def gate_error(text):
    if not text.strip():
        return "gate: text is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return f"gate: text is {len(text)} characters, over the {MAX_CHARS} limit"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"gate: text is not valid UTF-8: {exc}"
    return None


def write_entry(text, out_dir):
    path = Path(out_dir) / OUT_NAME
    tmp_path = path.with_suffix(".txt.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path.write_text(text + "\n", encoding="utf-8", newline="\n")
        tmp_path.chmod(0o644)
        tmp_path.replace(path)
    except OSError as exc:
        print(f"error: could not write {path}: {exc}", file=sys.stderr)
        try:
            tmp_path.unlink()
        except OSError:
            pass
        return 1
    with open(path, encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != text + "\n":
        print(f"error: wrote {path} but contents do not match", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


def main():
    error = gate_error(TEXT)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    return write_entry(TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    raise SystemExit(main())
