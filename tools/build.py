"""Apply a translation table to the map and write a new .w3x.
usage: build.py MAP RAWDIR TABLE.json LANG OUT.w3x
TABLE.json: {cn_segment: {"en": ..., "vi": ...}}"""
import sys, os, json, struct, zlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mpq import MPQ, encrypt, hash_str
from sources import *

MAP, RAW, TABLE, LANG, OUT = sys.argv[1:6]
table = json.load(open(TABLE, encoding='utf-8'))
miss = set()
def lookup(seg):
    t = table.get(seg)
    if t is None: miss.add(seg); return None
    return t[LANG]

def rd(p): return open(os.path.join(RAW, p), 'rb').read()
new = {}
for f in TXT_FILES:
    b = rd(f); bom = b.startswith(b'\xef\xbb\xbf')
    t = b.decode('utf-8-sig')
    t2 = walk_txt(t, lambda k, v: translate_txt_value(v, lookup))
    new[f] = (b'\xef\xbb\xbf' if bom else b'') + t2.encode('utf-8')

def jfix(s):
    tr = translate_text(s, lookup)
    tr = tr.replace('"', "'")
    # keep JASS literals under ~1000 bytes by splitting into concatenations
    if len(tr.encode('utf-8')) > 900:
        parts, cur = [], ''
        for ch in tr:
            if len((cur + ch).encode('utf-8')) > 800 and not cur.endswith('\\'):
                parts.append(cur); cur = ''
            cur += ch
        parts.append(cur)
        tr = '"+"'.join(parts)
    return tr
src_j = rd('war3map.j').decode('utf-8')
# numeric bug fixes in the ORIGINAL script (tools/jass_fixes.json), applied before the text is translated; each must match exactly once
for fx in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jass_fixes.json'), encoding='utf-8')):
    assert src_j.count(fx['old']) == 1, ('jass fix does not match exactly once: ' + fx['why'])
    src_j = src_j.replace(fx['old'], fx['new'])
new['war3map.j'] = walk_j(src_j, jfix).encode('utf-8')
new['Units/DestructableData.slk'] = walk_slk_names(rd('Units/DestructableData.slk').decode('utf-8'),
                                                   lambda s: translate_text(s, lookup)).encode('utf-8')
new['war3map.w3i'] = walk_w3i(rd('war3map.w3i'), lambda s: translate_text(s, lookup))
new['war3map.w3d'] = walk_w3o(rd('war3map.w3d'), lambda s: translate_text(s, lookup))

# ---------- repack ----------
m = MPQ(MAP)
d = m.data
blocks = list(m.blocks)
repl = {}
for name, data in new.items():
    bi = m.find(name.replace('/', '\\'))
    assert bi is not None, name
    if data == rd(name): continue
    repl[bi] = data

def pack_file(data, sector):
    n = (len(data) + sector - 1) // sector
    secs = []
    for i in range(n):
        raw = data[i * sector:(i + 1) * sector]
        c = b'\x02' + zlib.compress(raw, 9)
        secs.append(c if len(c) < len(raw) else raw)
    offs = [4 * (n + 1)]
    for s in secs: offs.append(offs[-1] + len(s))
    return struct.pack('<%dI' % (n + 1), *offs) + b''.join(secs)

body = bytearray()
newblocks = []
for bi, (pos, csize, fsize, flags) in enumerate(blocks):
    off = 32 + len(body)
    if bi in repl:
        blob = pack_file(repl[bi], m.sector)
        fsize = len(repl[bi])
        flags = 0x80000200
    else:
        blob = d[m.base + pos: m.base + pos + csize]
    body += blob
    newblocks.append((off, len(blob), fsize, flags))
htpos = 32 + len(body)
ht_raw = d[m.base + m.header['htpos']: m.base + m.header['htpos'] + len(m.hashes) * 16]
btpos = htpos + len(ht_raw)
bt = b''.join(struct.pack('<IIII', *b) for b in newblocks)
bt_enc = encrypt(bt, hash_str('(block table)', 3))
asize = btpos + len(bt_enc)
hdr = struct.pack('<4sIIHHIIII', b'MPQ\x1a', 32, asize, 0, m.header['sshift'], htpos, btpos, len(m.hashes), len(newblocks))

pre = bytearray(d[:m.base])
if pre[:4] == b'HM3W':
    # translate map name in the HM3W header
    e = pre.index(b'\0', 8)
    nm = pre[8:e].decode('utf-8', 'replace')
    nn = translate_text(nm, lookup).encode('utf-8')
    rest = bytes(pre[e:])
    blob = pre[:8] + nn + rest
    pre = bytearray(blob[:m.base]) if len(blob) >= m.base else bytearray(blob + b'\0' * (m.base - len(blob)))
open(OUT, 'wb').write(bytes(pre) + hdr + bytes(body) + ht_raw + bt_enc)
print('replaced', len(repl), 'files; untranslated segments:', len(miss), '->', OUT, os.path.getsize(OUT))
json.dump(sorted(miss), open(OUT + '.missing.json', 'w'), ensure_ascii=False, indent=0)
