#!/usr/bin/env python3
"""Makes out/Glyph-Space.sh: the program, its version and its Dutch texts in one file that starts with sh."""
import os
from pathlib import Path

here = Path(__file__).resolve().parent
version = (here / "VERSION").read_text().strip()
code = (here / "src" / "glyph-space").read_text()
dutch = dict(ln.split(" = ", 1) for ln in (here / "src" / "nl.txt").read_text().splitlines() if " = " in ln and not ln.startswith("#"))


def put(old, new):
    global code
    assert code.count(old) == 1, f"not found once: {old!r}"
    code = code.replace(old, new)


put("#!/usr/bin/env python3\n", """#!/bin/sh
'''exec' /usr/bin/python3 "$0" "$@"
' '''
# Glyph Space as one loose file:   sh Glyph-Space.sh [FOLDER]
# Made by build.py from https://github.com/DRetro83/glyph-space - change it there, not here.
# (The lines above start it with Python, which is on every Glyph and Debian desktop.)
""")
put("import gi\n\ngi.require", f"""if sys.argv[1:] == ["--version"]:
    sys.exit(print("Glyph Space {version}"))
try:
    import gi
except ImportError:
    sys.exit("Glyph Space needs one more package:  sudo apt install python3-gi gir1.2-gtk-3.0 python3-gi-cairo")

gi.require""")
put("CONF = Path(os.environ", f"""# this loose file brings its own Dutch
_NL = {dutch!r}
try:
    _conf = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "glyph" / "glyph.conf"
    _dutch = [ln.split("=", 1)[1].strip() for ln in _conf.read_text().splitlines() if ln.startswith("lang=")][-1] == "nl"
except (OSError, IndexError):
    _dutch = (os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES") or os.environ.get("LANG") or "").startswith("nl")
if _dutch:
    _more = _

    def _(s):
        return _NL.get(s) or (_NL[s.rstrip("…")] + "…" if s.endswith("…") and s.rstrip("…") in _NL else _more(s))

CONF = Path(os.environ""")
out = here / "out"
out.mkdir(exist_ok=True)
f = out / "Glyph-Space.sh"
f.write_text(code)
os.chmod(f, 0o755)
print(f"{f.relative_to(here)}: Glyph Space {version}, {len(dutch)} Dutch texts")
