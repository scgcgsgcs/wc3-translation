#!/bin/sh
# Type/syntax-check the script of a generated map with pjass against the game's own declarations.
# usage: sh check_jass.sh [MAP.w3x]   (needs git, gcc, make, flex, bison; on Debian/Ubuntu: apt-get update && apt-get install -y flex bison)
set -e
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$HERE; while [ ! -f "$ROOT/tools/mpq.py" ] && [ "$ROOT" != / ]; do ROOT=$(dirname "$ROOT"); done
MAP=${1:-$ROOT/maps/AkatsukiDefense_2_13_en_simpleshop.w3x}; T=${TMPDIR:-/tmp}/jchk; mkdir -p "$T"; cd "$T"
[ -x pjass/pjass ] || { git clone -q --depth 1 https://github.com/lep/pjass && (cd pjass && make >/dev/null 2>&1); }
D=https://raw.githubusercontent.com/sumneko/w3x2lni/HEAD/data/enUS-1.27.1/mpq/Scripts
for f in Common.j Blizzard.j; do [ -s $f ] || curl -sfL -o $f $D/$f; done
python3 - "$MAP" "$ROOT" <<'PY'
import sys; sys.path.insert(0, sys.argv[2] + '/tools'); from mpq import MPQ
open('map.j', 'wb').write(MPQ(sys.argv[1]).read('war3map.j'))
PY
./pjass/pjass Common.j Blizzard.j map.j
