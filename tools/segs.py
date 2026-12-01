"""Segmenter: turns raw strings into translatable masked segments and back.

A segment = one line of text (split on |n / newlines). Numbers are masked as {0},{1}...
Colour codes |cAARRGGBB and |r stay inline (translator must keep them).
"""
import re
HAN = re.compile(r'[㐀-鿿豈-﫿]')
LINESPLIT = re.compile(r'(\|n|\|N|\\n|\r\n|\n)')
NUM = re.compile(r'(?<![A-Za-z_|{])[-+]?\d+(?:\.\d+)?(?![0-9A-Fa-f]*\|r)?')
NUM = re.compile(r'(?<![A-Za-z0-9_|.])\d+(?:\.\d+)?')
COLOR = re.compile(r'\|[cC][0-9a-fA-F]{8}')
FILEEXT = re.compile(r'\.(mdl|mdx|blp|tga|wav|mp3|txt|slk|fdf|toc|ai|j|lua)\b', re.I)

def _protect_colors(s):
    cols = []
    def rep(m):
        cols.append(m.group(0)); return chr(0xE000 + len(cols) - 1)
    return COLOR.sub(rep, s), cols

def mask(piece):
    """returns (lead, masked, trail, nums) or None if nothing to translate."""
    if not HAN.search(piece): return None
    core = piece.strip()
    lead = piece[:len(piece) - len(piece.lstrip())]
    trail = piece[len(piece.rstrip()):]
    prot, cols = _protect_colors(core)
    nums = []
    def rep(m):
        nums.append(m.group(0)); return '{%d}' % (len(nums) - 1)
    masked = NUM.sub(rep, prot)
    masked = re.sub('[\ue000-\ue0ff]', lambda m: cols[ord(m.group(0)) - 0xE000], masked)
    return lead, masked, trail, nums

def unmask(tr, nums):
    def rep(m):
        i = int(m.group(1)); return nums[i] if i < len(nums) else m.group(0)
    return re.sub(r'\{(\d+)\}', rep, tr)

def split_lines(v):
    """yield (is_text, piece); pieces concatenate back to v."""
    for p in LINESPLIT.split(v):
        if p == '': continue
        yield (not LINESPLIT.fullmatch(p), p)

def translate_text(v, lookup):
    """translate one plain string using lookup(masked)->translation or None."""
    out = []
    for is_text, p in split_lines(v):
        if not is_text: out.append(p); continue
        r = mask(p)
        if not r: out.append(p); continue
        lead, masked, trail, nums = r
        tr = lookup(masked)
        if tr is None: out.append(p); continue
        out.append(lead + unmask(tr, nums) + trail)
    return ''.join(out)

def iter_segments(v):
    for is_text, p in split_lines(v):
        if is_text:
            r = mask(p)
            if r: yield r[1]

# ---- txt (profile) values: comma separated items, quotes group ----
def split_items(v):
    items, cur, q = [], [], False
    for ch in v:
        if ch == '"': q = not q; cur.append(ch)
        elif ch == ',' and not q: items.append(''.join(cur)); cur = []
        else: cur.append(ch)
    items.append(''.join(cur))
    return items

def txt_value_segments(v):
    for it in split_items(v):
        yield from iter_segments(it.replace('"', ''))

def translate_txt_value(v, lookup):
    out = []
    for it in split_items(v):
        inner = it.replace('"', '')
        if not HAN.search(inner): out.append(it); continue
        tr = translate_text(inner, lookup)
        tr = tr.replace('"', "'")
        if ',' in tr or (it.startswith('"') and it.endswith('"') and len(it) > 1):
            tr = '"' + tr + '"'
        out.append(tr)
    return ','.join(out)
