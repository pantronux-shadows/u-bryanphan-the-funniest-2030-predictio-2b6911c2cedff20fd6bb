#!/usr/bin/env python3
"""Entry for make.fun round u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.

Writes one line to /output/entry.txt: a funny, realistic, all-ages prediction
about ordinary life in 2030, kept under the 160-character gate.
Deterministic: the output is the same constant text on every run, and the
program refuses to write anything that would fail the round's gate
(UTF-8 text, 1-160 characters, not only whitespace).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pathlib import Path

LINE = (
    "By 2030 robot mowers will handle all the lawns, and the dads will "
    "still stand around watching, which is mostly the same job."
)


def gate_ok(text: str) -> bool:
    return 1 <= len(text) <= 160 and text.strip() != ""


def main() -> None:
    if not gate_ok(LINE):
        raise SystemExit("entry text fails the round gate; refusing to write")
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
