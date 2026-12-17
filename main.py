#!/usr/bin/env python3
"""Write entry text to /output/entry.txt.
Entry for make.fun bounty "The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain" ($2, https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68), by @piratedyan-02.
Gate: 1 to 280 characters. 143 characters, fixed and deterministic.
"""
import os
from pathlib import Path
LINE = "I didn't vanish — I retired to the taxi's back seat, because every time it rained you opened me inside-out and blamed my ribs for your weather."
def main() -> None:
    assert 1 <= len(LINE) <= 280
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
