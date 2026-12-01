import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sources import *

RAW = sys.argv[1]; OUT = sys.argv[2]
segs = {}
def note(seg, src, key, full):
    e = segs.setdefault(seg, {'n': 0, 'src': set(), 'ex': None})
    e['n'] += 1; e['src'].add(src + ':' + key)
    if e['ex'] is None or (len(full) < len(e['ex']) and len(full) > len(seg)): e['ex'] = full[:300]

def rd(p): return open(os.path.join(RAW, p), 'rb').read()

for f in TXT_FILES:
    t = rd(f).decode('utf-8-sig')
    def fn(k, v, f=f):
        for s in txt_value_segments(v): note(s, os.path.basename(f), k, v)
    walk_txt(t, fn)

j = rd('war3map.j').decode('utf-8')
def fj(s):
    for x in iter_segments(s): note(x, 'j', 'str', s)
walk_j(j, fj)

walk_slk_names(rd('Units/DestructableData.slk').decode('utf-8', 'replace'),
               lambda s: [note(x, 'slk', 'DestName', s) for x in iter_segments(s)] and None)
walk_w3i(rd('war3map.w3i'), lambda s: [note(x, 'w3i', 'str', s) for x in iter_segments(s)] and None)
walk_w3o(rd('war3map.w3d'), lambda s: [note(x, 'w3d', 'str', s) for x in iter_segments(s)] and None)

out = {k: {'n': v['n'], 'src': sorted(v['src'])[:6], 'ex': v['ex'] if v['ex'] != k else ''} for k, v in segs.items()}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=0)
print(len(out), 'segments', sum(len(HAN.findall(k)) for k in out), 'han chars')
