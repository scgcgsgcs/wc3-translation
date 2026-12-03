#!/usr/bin/env python3
"""Static checks on the generated map (cannot replace an in-game test).
usage: python3 validate_shop_map.py [ORIGINAL.w3x] [GENERATED.w3x]"""
import sys, os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = HERE   # repo root = nearest parent holding tools/mpq.py and maps/ (works whether this folder sits at the root or nested)
while not (os.path.isfile(os.path.join(ROOT, 'tools', 'mpq.py')) and os.path.isdir(os.path.join(ROOT, 'maps'))):
    if os.path.dirname(ROOT) == ROOT: raise SystemExit('repo root (tools/ + maps/) not found above ' + HERE)
    ROOT = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from mpq import MPQ
A = MPQ(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'maps', 'AkatsukiDefense_2_13_en.w3x'))
B = MPQ(sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'maps', 'AkatsukiDefense_2_13_en_simpleshop.w3x'))
errs = []; notes = []
def err(m): errs.append(m)
def rd(m, n): return m.read(n.replace('/', '\\')).decode('utf-8-sig')
def func(text):
    d = collections.OrderedDict(); cur = None
    for l in text.replace('\r', '').split('\n'):
        m = re.match(r'^\[(\w{4})\]$', l)
        if m: cur = m.group(1); d[cur] = {}; continue
        if cur and '=' in l: k, v = l.split('=', 1); d[cur][k] = v
    return d
def ids(text): return re.findall(r'C;X1;Y(\d+);K"(\w{4})"', text)
def slot(s):
    p = ((s or '') + ',').split(',')
    return (int(p[1]) if p[1].strip() else 0) * 4 + (int(p[0]) if p[0].strip() else 0)
SLKN = ['UnitData', 'UnitBalance', 'UnitUI', 'UnitAbilities', 'UnitWeapons']
old = {n: set(i for y, i in ids(rd(A, 'Units/%s.slk' % n))) for n in SLKN}
new = {n: ids(rd(B, 'Units/%s.slk' % n)) for n in SLKN}
added = set(i for y, i in new['UnitBalance']) - old['UnitBalance']
for n in SLKN:
    nid = [i for y, i in new[n]]; ys = [int(y) for y, i in new[n]]
    if len(set(nid)) != len(nid): err('%s: duplicate ids' % n)
    if ys != list(range(2, 2 + len(ys))): err('%s: row numbers not contiguous' % n)
    if set(nid) - old[n] != added: err('%s: added ids differ from UnitBalance' % n)
    b = re.search(r'^B;X\d+;Y(\d+)', rd(B, 'Units/%s.slk' % n), re.M)
    if int(b.group(1)) != max(ys): err('%s: B; header says %s rows, last row is %d' % (n, b.group(1), max(ys)))
notes.append('%d new unit ids in all five SLKs' % len(added))
UF_old, UF = func(rd(A, 'Units/HumanUnitFunc.txt')), func(rd(B, 'Units/HumanUnitFunc.txt'))
IF = func(rd(B, 'Units/ItemFunc.txt')); itd = set(i for y, i in ids(rd(B, 'Units/ItemData.slk')))
for u in added:
    if u not in UF: err('%s has no Func section' % u); continue
    f = UF[u]
    if 'Name' not in f: err('%s: no Name' % u)
    if 'Sellunits' not in f and 'Sellitems' not in f and ('Art' not in f or 'Buttonpos' not in f): err('%s: missing Art/Buttonpos' % u)
shops = [u for u in added if 'Sellunits' in UF[u] or 'Sellitems' in UF[u]] + ['n00P', 'n00O', 'h000']
allunits = set(i for y, i in new['UnitBalance'])
for s in shops:
    su = [x for x in UF[s].get('Sellunits', '').split(',') if x]; si = [x for x in UF[s].get('Sellitems', '').split(',') if x]
    for x in su:
        if x not in allunits: err('%s sells unknown unit %s' % (s, x))
    for x in si:
        if x not in itd: err('%s sells unknown item %s' % (s, x))
    pos = collections.defaultdict(list); n0 = len(errs)
    for x in su: bp = UF.get(x, {}).get('Buttonpos'); pos[slot(bp)].append(('U:' + x, bp is not None))
    for x in si: bp = IF.get(x, {}).get('Buttonpos'); pos[slot(bp)].append(('I:' + x, bp is not None))
    for p, l in pos.items():   # buttons with no Buttonpos at all are auto-placed by the engine (the original h000 relies on it)
        if len(l) > 1 and any(e for _, e in l): err('%s slot %d collision: %s' % (s, p, [n for n, _ in l]))
    if s in ('n00P', 'n00O', 'h000'): notes.append('%s (%s) sells %d units + %d items: %s' % (s, UF[s].get('Name'), len(su), len(si), 'no slot collisions' if len(errs) == n0 else 'PROBLEMS'))
notes.append('%d shop definitions checked' % len(shops))
# ---------- script ----------
J0, J1 = rd(A, 'war3map.j'), rd(B, 'war3map.j')
import difflib
l0, l1 = J0.split('\n'), J1.split('\n')
sm = difflib.SequenceMatcher(None, l0, l1, autojunk=False)
ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
for t, a1, a2, b1, b2 in ops:
    if t != 'insert': err('script: non-insert change at old line %d (%s)' % (a1 + 1, t))
notes.append('script diff: %d pure insertions, %d lines added, none removed or edited' % (len(ops), sum(o[4] - o[3] for o in ops)))
block = '\n'.join(l1[ops[1][3]:ops[1][4]]) if len(ops) > 1 else ''
code = [l.strip() for l in block.split('\n') if l.strip()]
def count(p): return sum(1 for l in code if re.match(p, l))
for a, b in (('function ', 'endfunction'), ('if ', 'endif'), ('loop', 'endloop')):
    if count(r'%s' % a) != count(r'%s$' % b): err('unbalanced %s/%s: %d vs %d' % (a.strip(), b, count(a), count(b + '$')))
defined = []
for i, l in enumerate(code):
    m = re.match(r'function (\w+) takes', l)
    if m: defined.append(m.group(1)); cur = m.group(1)
    for c in re.findall(r'(?:call |\bfunction )(ISH_\w+)', l):
        if c not in defined: err('%s uses %s before its definition' % (cur, c))
    if re.match(r'local ', l):
        prev = next((p for p in reversed(code[:i]) if not p.startswith('local ')), '')
        if not prev.startswith('function '): err('%s: local declared after a statement: %s' % (cur, l))
    if re.search(r'[^\x20-\x7e]', l): err('non-ASCII in generated script: %s' % l[:60])
for c in set(re.findall(r"'(Z\d{3})'", block)):
    if c not in allunits: err('script uses undefined unit %s' % c)
for g in ('ISH_HT', 'ISH_Trig', 'ISH_Shop'):
    if not re.search(r'^\w+ (array )?%s(=null)?$' % g, J1, re.M): err('global %s not declared' % g)
if J1.index('ISH_Shop') > J1.index('endglobals'): notes.append('globals declared before endglobals')
sp = [m.start() for m in re.finditer(r'call ISH_Spawn\(', J1)]
if len(sp) != 2: err('expected 2 ISH_Spawn calls, found %d' % len(sp))
notes.append('inserted script block: %d lines, functions %s' % (len(code), ', '.join(defined)))
print('\n'.join('ok   ' + n for n in notes)); print('\n'.join('FAIL ' + e for e in errs) if errs else 'No problems found by the static checks.')
sys.exit(1 if errs else 0)
