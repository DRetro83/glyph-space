#!/usr/bin/env python3
"""Glyph has Space built in. This puts the program and any new Dutch texts in a copy of the glyph repository:

  ./to-glyph.py ../glyph          copy
  ./to-glyph.py --check ../glyph  only say whether they are the same
"""
import shutil
import sys
from pathlib import Path

here, check = Path(__file__).resolve().parent, "--check" in sys.argv
glyph = Path([a for a in sys.argv[1:] if not a.startswith("--")][0])
mine, theirs = here / "src" / "glyph-space", glyph / "bin" / "glyph-space"
nl = glyph / "share" / "lang" / "nl.txt"
have = {ln.split(" = ", 1)[0] for ln in nl.read_text().splitlines() if " = " in ln}
new = [ln for ln in (here / "src" / "nl.txt").read_text().splitlines() if " = " in ln and ln[0] != "#" and ln.split(" = ", 1)[0] not in have]
same = theirs.exists() and theirs.read_bytes() == mine.read_bytes() and not new
if check:
    sys.exit(print("the same") if same else "Glyph has another version of Space: run ./to-glyph.py")
shutil.copy2(mine, theirs)
if new:
    with nl.open("a") as f:
        f.write("\n".join(new) + "\n")
print(f"copied; {len(new)} new Dutch texts")
