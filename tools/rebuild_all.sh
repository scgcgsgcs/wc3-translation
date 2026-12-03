#!/bin/bash
# Merges finished batches (work/out) and rebuilds the EN + VI maps into maps/.
# Usage: bash tools/rebuild_all.sh [path/to/original/AkatsukiDefens_2_13fix1.w3x]
# The original Chinese 2.13 map is only needed the first time (it is extracted to work/raw);
# it is not stored in this repo. Override the path with the first argument or ORIGINAL_MAP.
set -e
D=$(cd "$(dirname "$0")/.." && pwd)
MAP="${1:-${ORIGINAL_MAP:-$D/original/AkatsukiDefens_2_13fix1.w3x}}"
cd "$D/work"
if [ ! -d raw ] && [ ! -f "$MAP" ]; then
  echo "work/raw is missing and the original map was not found at: $MAP" >&2
  echo "Pass its path as the first argument or set ORIGINAL_MAP." >&2
  exit 1
fi
[ -d raw ] || python3 -I "$D/tools/extract.py" "$MAP" raw > /dev/null
python3 -I - <<'PY'
import json,glob,os
tr={}
for f in sorted(glob.glob('out/*.jsonl')):
    src={json.loads(l)['id']:json.loads(l)['cn'] for l in open('batches/'+os.path.basename(f))}
    for l in open(f):
        r=json.loads(l); tr[src[r['id']]]={'en':r['en'],'vi':r['vi']}
json.dump(tr,open('table.json','w'),ensure_ascii=False)
print('table entries',len(tr))
PY
for L in en vi; do
  python3 -I "$D/tools/build.py" "$MAP" raw table.json $L "$D/maps/AkatsukiDefense_2_13_$L.w3x"
done
