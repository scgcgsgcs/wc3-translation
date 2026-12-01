#!/bin/bash
# Run from anywhere: merges finished batches and rebuilds EN + VI maps into wc3-translation/maps/
set -e
D=$(cd "$(dirname "$0")/.." && pwd)
MAP="$D/../Assets/Etc/AkatsukiDefens_2_13fix1.w3x"
cd "$D/work"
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
