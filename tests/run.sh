#!/bin/sh
# Tests the built Glyph-Space.sh in a Home of its own; your real Home is never touched.
#   tests/run.sh [TEST…]     SHOTS=folder keeps screenshots      as root also: drives
set -u
cd "$(dirname "$0")/.." || exit 1
python3 build.py || exit 1
PY=${PY:-/usr/bin/python3}
SPACE=$PWD/out/Glyph-Space.sh; export SPACE PYTHONDONTWRITEBYTECODE=1; export SHOTS="${SHOTS:-}"
BASE=$(mktemp -d /var/tmp/glyph-space-test.XXXXXX) || exit 1
trap 'rm -rf "$BASE"' EXIT
[ $# -gt 0 ] || { set -- basis search duplicates layout lists partitions system folders; [ "$(id -u)" = 0 ] && set -- "$@" drives; }
bad=0
for t in "$@"; do
    HOME=$BASE/$t; export HOME XDG_CONFIG_HOME= XDG_DATA_HOME= XDG_STATE_HOME= XDG_CACHE_HOME=
    unset XDG_CONFIG_HOME XDG_DATA_HOME XDG_STATE_HOME XDG_CACHE_HOME
    mkdir -p "$HOME/.config/glyph"; echo lang=nl > "$HOME/.config/glyph/glyph.conf"; : > "$HOME/.glyph-space-test"
    [ -z "${GLYPHCONF:-}" ] || cp -r "$GLYPHCONF"/. "$HOME/.config/glyph/"
    timeout 240 xvfb-run -a -s "-screen 0 1200x800x24" "$PY" "tests/$t.py" > "$BASE/$t.log" 2>&1; rc=$?
    grep -E '^(OK|FOUT)' "$BASE/$t.log"
    if [ $rc != 0 ] || grep -qE '^FOUT|^Traceback' "$BASE/$t.log"; then echo "!! $t failed ($rc)"; tail -30 "$BASE/$t.log"; bad=1; fi
done
[ $bad = 0 ] && echo "all good"
exit $bad
