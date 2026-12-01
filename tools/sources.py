"""Enumerate every translatable string in the extracted map, and rewrite them.
Both collection and application go through the same walkers so they stay in sync."""
import re, os, struct
from segs import *

TXT_FILES = ['Units/HumanAbilityFunc.txt', 'Units/HumanUnitFunc.txt', 'Units/ItemFunc.txt',
             'Units/NeutralAbilityFunc.txt', 'Units/HumanUpgradeFunc.txt', 'Units/CommandStrings.txt',
             'Units/CommandFunc.txt', 'war3mapSkin.txt', 'war3mapMisc.txt']
SKIP_KEY = re.compile(r'(art|model|sound|file|order|hotkey|buttonpos|anim|attach|missile|specialattach)', re.I)
SKIP_KEY_EXACT = {'Missileart', 'TargetArt', 'CasterArt', 'SpecialArt', 'EffectArt', 'Buffart', 'Art', 'ResearchArt', 'Unart'}

def walk_txt(text, fn):
    """fn(key, value) -> new value or None. returns new text."""
    lines = text.split('\n')
    for i, line in enumerate(lines):
        if not line or line.startswith('[') or line.startswith('//') or '=' not in line: continue
        k, v = line.split('=', 1)
        cr = ''
        if v.endswith('\r'): v, cr = v[:-1], '\r'
        if k in SKIP_KEY_EXACT or SKIP_KEY.search(k) and k.lower() not in ('tip', 'ubertip'):
            continue
        if not HAN.search(v) or FILEEXT.search(v): continue
        nv = fn(k, v)
        if nv is not None: lines[i] = k + '=' + nv + cr
    return '\n'.join(lines)

STR_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')
def j_literal_ok(j, m):
    s = m.group(1)
    if not HAN.search(s) or FILEEXT.search(s): return False
    before = j[max(0, m.start() - 6):m.start()].rstrip()
    after = j[m.end():m.end() + 6].lstrip()
    if before.endswith(('==', '!=')) or after.startswith(('==', '!=')): return False
    return True

def walk_j(j, fn):
    out, last = [], 0
    for m in STR_RE.finditer(j):
        if not j_literal_ok(j, m): continue
        nv = fn(m.group(1))
        if nv is None: continue
        out.append(j[last:m.start()]); out.append('"' + nv + '"'); last = m.end()
    out.append(j[last:])
    return ''.join(out)

# ---- SLK: only Name column of DestructableData ----
def walk_slk_names(text, fn, colname='Name'):
    lines = text.split('\n'); col = None; curx = None
    for i, line in enumerate(lines):
        if line.startswith('C;'):
            parts = line.split(';')
            y = [p for p in parts if p.startswith('Y')]
            xs = [p for p in parts if p.startswith('X')]
            if xs: curx = xs[0]
            kp = [p for p in parts if p.startswith('K')]
            if not kp: continue
            val = ';'.join(parts[parts.index(kp[0]):])[1:]
            if y and y[0] == 'Y1' and val.strip('"\r') == colname: col = curx
            elif curx == col and col and val.startswith('"'):
                inner = val.rstrip('\r')[1:-1]
                if HAN.search(inner) and not FILEEXT.search(inner):
                    nv = fn(inner)
                    if nv is not None:
                        pre = ';'.join(parts[:parts.index(kp[0])])
                        lines[i] = pre + ';K"' + nv.replace('"', "'") + '"' + ('\r' if line.endswith('\r') else '')
    return '\n'.join(lines)

# ---- w3i (TFT v25) ----
class R:
    def __init__(s, b): s.b = b; s.p = 0
    def i(s): v = struct.unpack_from('<i', s.b, s.p)[0]; s.p += 4; return v
    def f(s): s.p += 4
    def c(s, n=1): s.p += n
    def s(s):
        e = s.b.index(b'\0', s.p); v = s.b[s.p:e]; s.p = e + 1; return v

def walk_w3i(b, fn):
    """rewrites strings in w3i; fn(str)->str|None"""
    r = R(b); out = bytearray(); last = 0
    spans = []
    def S():
        st = r.p; v = r.s(); spans.append((st, r.p - 1, v))
    ver = r.i(); r.i(); r.i()
    S(); S(); S(); S()                    # name author desc players
    r.c(8 * 4 + 4 * 4)                    # camera bounds + complements
    r.i(); r.i(); flags = r.i(); r.c(1)   # w h flags tileset
    if ver >= 25:
        r.i(); S(); S(); S(); S()      # loading bg no., model path, text, title, subtitle
        r.i(); S(); S(); S(); S()      # game data set, prologue path, text, title, subtitle
        r.i(); r.f(); r.f(); r.f(); r.c(4); r.i()   # fog type, start, end, density, colour, weather
        S()                             # sound env
        r.c(1); r.c(4)                  # light env, water tint
    else:
        r.i(); S(); S(); S(); S(); S(); S()
    np = r.i()
    for _ in range(np):
        r.i(); r.i(); r.i(); r.i(); S(); r.f(); r.f(); r.i(); r.i()
    nf = r.i()
    for _ in range(nf):
        r.i(); r.i(); S()
    for st, en, v in spans:
        try: t = v.decode('utf-8')
        except UnicodeDecodeError: continue
        nv = fn(t) if HAN.search(t) else None
        if nv is None: continue
        out += b[last:st]; out += nv.encode('utf-8'); last = en
    out += b[last:]
    return bytes(out)

# ---- w3d (destructable/doodad mods, has level+data pointer) ----
def walk_w3o(b, fn, ext=True):
    r = R(b); out = bytearray(); last = 0; spans = []
    r.i()
    for _tbl in range(2):
        n = r.i()
        for _ in range(n):
            r.c(8); m = r.i()
            for _ in range(m):
                r.c(4)
                t = r.i()
                if ext: r.i(); r.i()
                if t == 3:
                    st = r.p; v = r.s(); spans.append((st, r.p - 1, v))
                else: r.c(4)
                r.c(4)
    for st, en, v in spans:
        try: t = v.decode('utf-8')
        except UnicodeDecodeError: continue
        if not HAN.search(t) or FILEEXT.search(t): continue
        nv = fn(t)
        if nv is None: continue
        out += b[last:st]; out += nv.encode('utf-8'); last = en
    out += b[last:]
    return bytes(out)
