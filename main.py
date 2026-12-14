#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

Entry for the make.fun bounty "The Fridge Texts at 3AM" ($2,
https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be), by @piratedyan-02.
Gate: 1-160 characters, UTF-8. 129 characters: the text a fridge would send its owner at 3am: dry, needy, observant.
Fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = '3:04 a.m. — you opened me, stared for a full minute, closed me, then came back with a spoon. We both know the cheesecake is gone.'

def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
