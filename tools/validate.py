import sys, json, re
inp, out = sys.argv[1], sys.argv[2]
HAN = re.compile(r'[㐀-鿿　-〿＀-￯]')
src = {}
for l in open(inp, encoding='utf-8'):
    if l.strip(): r = json.loads(l); src[r['id']] = r['cn']
got = {}; errs = []
for n, l in enumerate(open(out, encoding='utf-8')):
    if not l.strip(): continue
    try: r = json.loads(l)
    except Exception as e: errs.append(f'line {n+1}: bad json {e}'); continue
    got[r.get('id')] = r
def ph(s): return sorted(re.findall(r'\{\d+\}', s))
def cc(s): return (len(re.findall(r'\|[cC][0-9a-fA-F]{8}', s)), len(re.findall(r'\|[rR]', s)))
for i, cn in src.items():
    r = got.get(i)
    if r is None: errs.append(f'id {i}: missing'); continue
    for lang in ('en', 'vi'):
        t = r.get(lang)
        if not isinstance(t, str) or not t.strip(): errs.append(f'id {i} {lang}: empty'); continue
        if ph(t) != ph(cn): errs.append(f'id {i} {lang}: placeholders {ph(t)} != {ph(cn)}')
        if cc(t) != cc(cn): errs.append(f'id {i} {lang}: colour codes {cc(t)} != {cc(cn)}')
        if '"' in t or '\\' in t: errs.append(f'id {i} {lang}: contains " or backslash')
        if HAN.search(t): errs.append(f'id {i} {lang}: Chinese chars/punct left: {t[:60]}')
extra = set(got) - set(src)
if extra: errs.append(f'unknown ids {sorted(extra)[:10]}')
if errs:
    print(len(errs), 'problems'); print('\n'.join(errs[:80]))
else:
    print('OK', len(src))
