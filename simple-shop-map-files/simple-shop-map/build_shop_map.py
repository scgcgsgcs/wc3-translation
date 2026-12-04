#!/usr/bin/env python3
"""Build the "Simple Shop" variant of the English Akatsuki Defense map.

usage: python3 build_shop_map.py [SRC.w3x] [OUT.w3x]

Purple shop (n00P, "Combine One") becomes the Ultimate Items shop: 13 end-game items, click one to open a view
of its components (own shop unit per view, selected per player = the same trick the map uses for its "Back"
tab), click a crafted component to go deeper, Back returns. Drop-only components open a view that sells the
existing Challenge fight button that drops them.
Flag shop (n00O, Challenge Room; also h000 Asano) is NOT changed (the Training Room tab works as in the normal map).
Crafting itself is untouched: the original Combine buttons are re-used inside the views.
See HANDOFF.md for the reasoning and the facts this relies on."""
import sys, os, re, json, struct, zlib, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = HERE   # repo root = nearest parent holding tools/mpq.py and maps/ (works whether this folder sits at the root or nested)
while not (os.path.isfile(os.path.join(ROOT, 'tools', 'mpq.py')) and os.path.isdir(os.path.join(ROOT, 'maps'))):
    if os.path.dirname(ROOT) == ROOT: raise SystemExit('repo root (tools/ + maps/) not found above ' + HERE)
    ROOT = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from mpq import MPQ, encrypt, hash_str

SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'maps', 'AkatsukiDefense_2_13_en.w3x')
LANG = 'vi' if '_vi' in os.path.basename(SRC) else 'en'   # the shop texts follow the language of the source map
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'maps', 'Akatsuki_2_13_%s_shop.w3x' % LANG)   # short name: the 38-character name did not show up in the WC3 1.24 map list
VI = {'Back': 'Quay lại', 'Return to the previous list.': 'Quay về danh sách trước.', 'Next page': 'Trang sau', 'Show the next items.': 'Xem các vật phẩm tiếp theo.',
 'Previous page': 'Trang trước', 'Back to the first page.': 'Về trang đầu.', 'Ultimate Items': 'Vật phẩm tối thượng', 'Ultimate Items (page 2)': 'Vật phẩm tối thượng (trang 2)',
 'Drop: ': 'Rơi từ: ', 'Seiryu': 'Thanh Long', 'Byakko': 'Bạch Hổ', 'Suzaku': 'Chu Tước', 'Genbu': 'Huyền Vũ', 'Sacred Beast Heart': 'Tim Thánh Thú', 'Rogue Ninja': 'Ninja Đào Tẩu', 'Akatsuki': 'Akatsuki',
 'Merges automatically when your hero holds every part.': 'Tự ghép khi anh hùng giữ đủ nguyên liệu.',
 'Buy the Combine button (fee %d gold) with every part in your hero inventory.': 'Mua nút Ghép (phí %d vàng) khi anh hùng giữ đủ nguyên liệu.',
 'Buy the Combine button (fee %d Treasure) with every part in your hero inventory.': 'Mua nút Ghép (phí %d Bí bảo) khi anh hùng giữ đủ nguyên liệu.',
 'Buy it from the Sage of Six Paths with every part in your hero inventory.': 'Mua tại Lục Đạo Tiên Nhân khi anh hùng giữ đủ nguyên liệu.',
 '%s|n%s|n|cffffcc00Click|r to open the recipe.': '%s|n%s|n|cffffcc00Bấm|r để mở công thức.',
 '|cffff8080Drop only.|r %s|n|cffffcc00Click|r to see the fight.': '|cffff8080Chỉ rơi từ boss.|r %s|n|cffffcc00Bấm|r để xem trận đấu.',
 'Drop only: Challenge Quest.': 'Chỉ rơi từ: Nhiệm vụ thử thách.',
 'Drop only: fight Seiryu in the Challenge Room.': 'Chỉ rơi từ: đánh Thanh Long trong Phòng thử thách.',
 'Drop only: fight Byakko in the Challenge Room.': 'Chỉ rơi từ: đánh Bạch Hổ trong Phòng thử thách.',
 'Drop only: fight Suzaku in the Challenge Room.': 'Chỉ rơi từ: đánh Chu Tước trong Phòng thử thách.',
 'Drop only: fight Genbu in the Challenge Room.': 'Chỉ rơi từ: đánh Huyền Vũ trong Phòng thử thách.',
 'Drop only: Challenge any Sacred Beast.': 'Chỉ rơi từ: thách đấu một Thánh Thú bất kỳ.',
 'Reward for turning in your 10th quest (the 5000 gold quest).': 'Phần thưởng khi trả nhiệm vụ thứ 10 (nhiệm vụ 5000 vàng).'}
def T(x):
    if LANG == 'en': return x
    assert x in VI, 'no Vietnamese text for: ' + x
    return VI[x]
INCLUDE_TREASURE_BUILD = True    # put the 4 Treasure-paid Sage recipes in the shop (may bypass the Sage shop unlock)
STACK_OFFSET = (0., -250.)       # where the hidden view shops are put relative to the shop cluster
# The 5 final items a build needs come first, in the order they are usually built: Hiten, Shigure, Chakra Fruit [Fake],
# Sage Robe, Tailed Beast Sage Orb (slots 0-4). They are pinned to those slots (button position = list position).
MAIN1 = ['whwd', 'fgrd', 'fgsk', 'rde4', 'ofro', 'rre1', 'plcl', 'pomn', 'rst1', 'I01Y']   # on the purple shop itself
MAIN2 = ['ches', 'gmfr', 'I001']
PIN = {i: k for k, i in enumerate(MAIN1)}; PIN.update({i: k for k, i in enumerate(MAIN2)})
DROPS = collections.OrderedDict([   # drop view -> (title, challenge item buttons, text)
 ('seiryu', ('Seiryu', ['mcou'], 'Seiryu Scale drops 75% of the time and Sacred Beast Heart 35%. Buy the Challenge button below to fight Seiryu.')),
 ('byakko', ('Byakko', ['dsum'], 'Byakko Claw drops 75% of the time and Sacred Beast Heart 35%. Buy the Challenge button below to fight Byakko.')),
 ('suzaku', ('Suzaku', ['kpin'], 'Suzaku Feather drops 75% of the time and Sacred Beast Heart 35%. Buy the Challenge button below to fight Suzaku.')),
 ('genbu', ('Genbu', ['rde1'], 'Genbu Armor drops 75% of the time and Sacred Beast Heart 35%. Buy the Challenge button below to fight Genbu.')),
 ('heart', ('Sacred Beast Heart', ['mcou', 'dsum', 'kpin', 'rde1'], 'Sacred Beast Heart drops 35% of the time from any of the four Sacred Beasts. Pick a Challenge button below.')),
 ('rogue', ('Rogue Ninja', ['rat6'], 'Rogue Ninja Proof always drops from this fight and Rogue Ninja Headband 65% of the time.')),
 ('akatsuki', ('Akatsuki', ['rag1'], 'Akatsuki Proof always drops from this fight and Akatsuki Ring 65% of the time.'))])
NODE_DROP = {'I01R': 'seiryu', 'I01S': 'byakko', 'I01T': 'suzaku', 'I01U': 'genbu', 'gomn': 'heart',
             'I00H': 'rogue', 'cnob': 'rogue', 'I00K': 'akatsuki', 'modt': 'akatsuki'}
EXTRA_SRC = {'mnst': 'Ominous Chakra Stone: reward for turning in your 10th quest (the 5000 gold quest).'}

def rd(name): return M.read(name.replace('/', '\\'))
def strip(s): return re.sub(r'\|c[0-9a-fA-F]{8}|\|r', '', s or '').strip('"')
def jstr(s): return s.replace('"', "'").replace('\\', '/')
def pos_slot(s):
    p = ((s or '') + ',').split(',')
    return (int(p[1]) if p[1].strip() else 0) * 4 + (int(p[0]) if p[0].strip() else 0)

# ---------- txt / slk helpers ----------
def parse_func(text):
    d = collections.OrderedDict(); cur = None
    for l in text.replace('\r', '').split('\n'):
        m = re.match(r'^\[(\w{4})\]$', l)
        if m: cur = m.group(1); d[cur] = collections.OrderedDict(); continue
        if cur and '=' in l: k, v = l.split('=', 1); d[cur][k] = v
    return d
def set_key(text, uid, key, value):
    lines = text.split('\n'); i = lines.index('[%s]' % uid) if '[%s]' % uid in lines else None
    assert i is not None, uid
    j = i + 1
    while j < len(lines) and not lines[j].startswith('['): j += 1
    for k in range(i + 1, j):
        if lines[k].startswith(key + '='):
            if value is None: del lines[k]
            else: lines[k] = '%s=%s' % (key, value)
            return '\n'.join(lines)
    if value is not None: lines.insert(i + 1, '%s=%s' % (key, value))
    return '\n'.join(lines)
class Slk:
    def __init__(self, text):
        self.nl = '\r\n' if '\r\n' in text else '\n'; self.lines = text.replace('\r\n', '\n').split('\n')
        self.hdr = {}
        for l in self.lines:
            if re.match(r'C;X1;Y([2-9]|\d\d+);K"', l): break
            m = re.match(r'C;X(\d+);(?:Y1;)?K"(.*)"$', l)
            if m: self.hdr[m.group(2)] = int(m.group(1))
    def row(self, uid):
        for i, l in enumerate(self.lines):
            if re.fullmatch(r'C;X1;Y\d+;K"%s"' % re.escape(uid), l):
                cols = {}; j = i + 1
                while j < len(self.lines) and not re.match(r'C;X1;Y\d+;K"', self.lines[j]) and self.lines[j] != 'E':
                    m = re.match(r'C;X(\d+);K(.*)$', self.lines[j]); cols[int(m.group(1))] = m.group(2); j += 1
                return cols
        raise KeyError(uid)
    def append(self, rows):
        y = max(int(m.group(1)) for l in self.lines for m in [re.match(r'C;X1;Y(\d+);K"', l)] if m)
        out = []
        for uid, cols in rows:
            y += 1; out.append('C;X1;Y%d;K"%s"' % (y, uid))
            out += ['C;X%d;K%s' % (c, cols[c]) for c in sorted(cols) if c != 1]
        e = max(i for i, l in enumerate(self.lines) if l == 'E'); self.lines[e:e] = out
        for i, l in enumerate(self.lines):
            if l.startswith('B;'): self.lines[i] = re.sub(r'Y\d+', 'Y%d' % y, l); break
    def text(self): return self.nl.join(self.lines)

M = MPQ(SRC)
J = rd('war3map.j').decode('utf-8')
HUF = rd('Units/HumanUnitFunc.txt').decode('utf-8-sig'); ITF = rd('Units/ItemFunc.txt').decode('utf-8-sig')
UF, IF = parse_func(HUF), parse_func(ITF)
# Ninja Sword.Body Soul (hcun) has no Buttonpos, so it sits at the top-left like the Chakra Blade Combine button. It is only sold in
# Buy Finished Items (slots 8-10 free there), so give it an explicit free slot; this is the only change to an original shop layout.
ITEM_MOVE = {'hcun': '0,2'}
for _k, _v in ITEM_MOVE.items(): ITF = set_key(ITF, _k, 'Buttonpos', _v); IF[_k]['Buttonpos'] = _v
SLKN = ['UnitData', 'UnitBalance', 'UnitUI', 'UnitAbilities', 'UnitWeapons']
SLK = {n: Slk(rd('Units/%s.slk' % n).decode('utf-8')) for n in SLKN}
ITD = Slk(rd('Units/ItemData.slk').decode('utf-8'))
DATA = json.load(open(os.path.join(HERE, 'data', 'recipes.json'), encoding='utf-8'))
REC, SOURCES = DATA['recipes'], DATA['sources']
assert sorted(MAIN1 + MAIN2) == sorted(DATA['main'])
name = lambda i: strip(IF[i]['Name'])
def unit_gold(u): return int(SLK['UnitBalance'].row(u).get(SLK['UnitBalance'].hdr['goldcost'], '0'))
def item_lumber(i): return int(ITD.row(i).get(ITD.hdr['lumbercost'], '0'))

# ---------- view graph ----------
reach = set()
def walk(i):
    reach.add(i)
    for a, q in REC.get(i, {}).get('comps', []): walk(a)
for i in MAIN1 + MAIN2: walk(i)
crafted = sorted([i for i in reach if i in REC], key=name)
# base items an original shop sells are put into the view as the REAL item, so they can be bought right inside the recipe view
SOLD_BY = collections.defaultdict(list)
for _u, _f in UF.items():
    for _i in (_f.get('Sellitems') or '').split(','):
        if _i: SOLD_BY[_i].append(_u)
REAL = sorted(i for i in reach if i not in REC and i not in NODE_DROP and SOLD_BY[i])
def real_slot(i): return pos_slot(IF[i].get('Buttonpos'))
def merged(i):
    c = collections.OrderedDict()
    for a, q in REC[i]['comps']: c[a] = c.get(a, 0) + q
    return list(c.items())
def build_of(i):
    b = REC[i].get('build')
    if b and b['type'] == 'item' and not INCLUDE_TREASURE_BUILD: return None
    return b
views = [None]  # 1-based
def addv(**k): views.append(k); return len(views) - 1
V_MAIN1 = addv(kind='main1', title=T('Ultimate Items'), utype='n00P', children=[(i, 1) for i in MAIN1])
V_MAIN2 = addv(kind='main2', title=T('Ultimate Items (page 2)'), children=[(i, 1) for i in MAIN2])
V_ITEM = {i: addv(kind='item', item=i, title=name(i) + ' = ' + ' + '.join(('%dx ' % q if q > 1 else '') + name(c) for c, q in merged(i)), children=merged(i), build=build_of(i)) for i in crafted}
V_DROP = {k: addv(kind='drop', title=T('Drop: ') + T(t[0]), items=t[1], text=t[2], children=[]) for k, t in DROPS.items()}
nodes = sorted(set(reach) - set(REAL), key=lambda i: (name(i), i))

# ---------- slot solver: one fixed Buttonpos per item node (0..9), Next/Prev/Back use slots 10/11 ----------
def native_slot(b):
    if not b: return None
    return pos_slot(UF[b['id']].get('Buttonpos') if b['type'] == 'unit' else IF[b['id']].get('Buttonpos'))
adj = {n: set() for n in nodes}; forbid = {n: set() for n in nodes}
for v in views[1:]:
    ch = [c for c, q in v['children'] if c not in REAL]; rs = [real_slot(c) for c, q in v['children'] if c in REAL]
    assert len(rs) == len(set(rs)), ('real items share a slot in', v['title'], rs)
    bs = native_slot(v.get('build'))
    assert bs is None or bs not in rs, ('Combine button slot taken by a real item in', v['title'])
    assert not set(rs) & {10, 11}, v['title']
    for a in ch:
        adj[a] |= set(ch) - {a}; forbid[a] |= set(rs)
        if bs is not None: forbid[a].add(bs)
slot = {}
for n, k in PIN.items():
    assert k not in forbid[n] and all(slot.get(a) != k for a in adj[n]), ('cannot pin', n, k)
    slot[n] = k
def solve():
    if len(slot) == len(nodes): return True
    cand = [n for n in nodes if n not in slot]
    n = min(cand, key=lambda x: len({0, 1, 2, 3, 4, 5, 6, 7, 8, 9} - forbid[x] - {slot[a] for a in adj[x] if a in slot}))
    for s in sorted({0, 1, 2, 3, 4, 5, 6, 7, 8, 9} - forbid[n] - {slot[a] for a in adj[n] if a in slot}):
        slot[n] = s
        if solve(): return True
        del slot[n]
    return False
assert solve(), 'no slot assignment, add duplicate node units'

# ---------- ids ----------
NID = {n: 'Z%03d' % k for k, n in enumerate(nodes)}
BACK11, BACK10, NEXT, PREV = 'Z200', 'Z201', 'Z210', 'Z211'
VID = {}
for k, v in enumerate(views[1:], 1): VID[k] = v.get('utype') or 'Z%03d' % (300 + k - 2)
def back_slot(v):
    s = native_slot(v.get('build')); used = {slot[c] if c in slot else real_slot(c) for c, q in v['children']}
    for cand in (11, 10):
        if cand != s and cand not in used: return cand
    raise AssertionError
def sell_lists(k):
    v = views[k]; su = []; si = []
    for c, q in v['children']:
        if c in REAL: si.append(c)
        else: su.append(NID[c])
    if v['kind'] == 'item':
        b = v.get('build')
        if b: (su if b['type'] == 'unit' else si).append(b['id'])
        su.append(BACK11 if back_slot(v) == 11 else BACK10)
    elif v['kind'] == 'drop':
        si += v['items']; su.append(BACK11)
    elif v['kind'] == 'main2': su += [PREV]
    elif v['kind'] == 'main1': su += [NEXT, 'ncpn']
    return su, si

# ---------- object data ----------
def src_name(i): return name(i)
def recipe_text(i, kids):
    parts = ' + '.join(('%dx ' % q if q > 1 else '') + name(c) for c, q in kids)
    b = build_of(i); r = REC[i]
    if r['kind'] == 'auto': how = T('Merges automatically when your hero holds every part.')
    elif b and b['type'] == 'unit': how = T('Buy the Combine button (fee %d gold) with every part in your hero inventory.') % unit_gold(b['id'])
    elif b: how = T('Buy the Combine button (fee %d Treasure) with every part in your hero inventory.') % item_lumber(b['id'])
    else: how = T('Buy it from the Sage of Six Paths with every part in your hero inventory.')
    return parts, how
def node_tip(i):
    if i in REC:
        parts, how = recipe_text(i, merged(i)); return T('%s|n%s|n|cffffcc00Click|r to open the recipe.') % (parts, how)
    if i in NODE_DROP: return T('|cffff8080Drop only.|r %s|n|cffffcc00Click|r to see the fight.') % T(SOURCES[i]['text'])
    return T(SOURCES[i]['text'])
new_func = []
def func(uid, **kv): new_func.append('[%s]\n' % uid + ''.join('%s=%s\n' % (k, v) for k, v in kv.items()))
for n in nodes:
    s = slot[n]; func(NID[n], Art=IF[n]['Art'], Buttonpos='%d,%d' % (s % 4, s // 4), Name=name(n), Tip=IF[n]['Name'], Ubertip=node_tip(n))
cancel = UF['ncpn']
func(BACK11, Art=cancel['Art'], Buttonpos='3,2', Name=T('Back'), Tip=T('Back'), Ubertip=T('Return to the previous list.'))
func(BACK10, Art=cancel['Art'], Buttonpos='2,2', Name=T('Back'), Tip=T('Back'), Ubertip=T('Return to the previous list.'))
func(NEXT, Art='ReplaceableTextures\\CommandButtons\\BTNReplay-SpeedUp.blp', Buttonpos='2,2', Name=T('Next page'), Tip=T('Next page'), Ubertip=T('Show the next items.'))
func(PREV, Art='ReplaceableTextures\\CommandButtons\\BTNReplay-SpeedDown.blp', Buttonpos='2,2', Name=T('Previous page'), Tip=T('Previous page'), Ubertip=T('Back to the first page.'))
for k, v in enumerate(views[1:], 1):
    if k == V_MAIN1: continue
    su, si = sell_lists(k); kv = collections.OrderedDict(Art=UF['n00P']['Art'], Name=v['title'])
    if su: kv['Sellunits'] = ','.join(su)
    if si: kv['Sellitems'] = ','.join(si)
    kv['Tip'] = ','; func(VID[k], **kv)
cloned = [(NID[n], 'owtw') for n in nodes] + [(u, 'owtw') for u in (BACK11, BACK10, NEXT, PREV)] + \
         [(VID[k], 'n00P') for k in range(1, len(views)) if k != V_MAIN1]
for f in SLKN:
    rows = []
    for uid, srcid in cloned:
        cols = dict(SLK[f].row(srcid))
        if srcid == 'owtw' and f == 'UnitBalance': cols[SLK[f].hdr['goldcost']] = '0'
        if srcid == 'owtw' and f == 'UnitAbilities': cols[SLK[f].hdr['abilList']] = '"Aloc"'
        rows.append((uid, cols))
    SLK[f].append(rows)
suM, siM = sell_lists(V_MAIN1)
HUF = set_key(HUF, 'n00P', 'Name', T('Ultimate Items')); HUF = set_key(HUF, 'n00P', 'Sellunits', ','.join(suM)); HUF = set_key(HUF, 'n00P', 'Sellitems', None)
# The Challenge Room shops (n00O flag, h000 Asano) are left exactly as in the normal map: the Training Room (tdx2) tab still opens the
# per-hero sub-shop with Self Challenge x4 and the level-limit / new-form fight.
HUF = HUF.rstrip('\n') + '\n\n' + '\n'.join(new_func)

# ---------- JASS ----------
def target(n):
    if n in REC: return ('open', V_ITEM[n])
    if n in NODE_DROP: return ('open', V_DROP[NODE_DROP[n]])
    return ('none', None)
NV = len(views) - 1
g = ['hashtable ISH_HT=null', 'trigger ISH_Trig=null', 'unit array ISH_Shop']
f = ['''function ISH_Go takes player p,integer v returns nothing
if ISH_Shop[v]!=null then
call SelectUnitForPlayerSingle(ISH_Shop[v],p)
endif
endfunction
function ISH_Pop takes integer pid returns integer
local integer d=LoadInteger(ISH_HT,1000+pid,1)
local integer v=1
if d>0 then
set v=LoadInteger(ISH_HT,1000+pid,10+d)
call SaveInteger(ISH_HT,1000+pid,1,d-1)
endif
return v
endfunction
function ISH_Open takes player p,integer pid,integer from,integer to returns nothing
local integer d=LoadInteger(ISH_HT,1000+pid,1)+1
call SaveInteger(ISH_HT,1000+pid,1,d)
call SaveInteger(ISH_HT,1000+pid,10+d,from)
call ISH_Go(p,to)
endfunction''']
disp = ['if id==\'%s\' or id==\'%s\' then\ncall RemoveUnit(sold)\ncall ISH_Go(p,ISH_Pop(pid))' % (BACK11, BACK10),
        'elseif id==\'%s\' then\ncall RemoveUnit(sold)\ncall ISH_Go(p,%d)' % (NEXT, V_MAIN2),
        'elseif id==\'%s\' then\ncall RemoveUnit(sold)\ncall ISH_Go(p,%d)' % (PREV, V_MAIN1)]
for n in nodes:
    kind, arg = target(n)
    disp.append("elseif id=='%s' then\ncall RemoveUnit(sold)\n" % NID[n] + ('call ISH_Open(p,pid,v,%d)' % arg if kind == 'open' else 'set v=v'))
f.append('function ISH_OnSell takes nothing returns nothing\nlocal unit shop=GetSellingUnit()\nlocal unit sold=GetSoldUnit()\nlocal integer id=GetUnitTypeId(sold)\n'
         'local integer v=LoadInteger(ISH_HT,GetHandleId(shop),0)\nlocal player p=GetOwningPlayer(GetBuyingUnit())\nlocal integer pid=GetPlayerId(p)\n'
         'if v==%d then\ncall SaveInteger(ISH_HT,1000+pid,1,0)\nendif\n' % V_MAIN1 + '\n'.join(disp) + '\nendif\nset shop=null\nset sold=null\nset p=null\nendfunction')
f.append('''function ISH_Make takes integer utype,integer v,real x,real y returns nothing
local unit u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),utype,x,y,270.)
set ISH_Shop[v]=u
call SaveInteger(ISH_HT,GetHandleId(u),0,v)
call TriggerRegisterUnitEvent(ISH_Trig,u,EVENT_UNIT_SELL)
set u=null
endfunction''')
stocks = ''.join("call AddUnitToStock(ISH_Shop[%d],'%s',%d,%d)\n" % (k, NID[c], q, q) for k in range(1, NV + 1) for c, q in views[k]['children'] if q > 1 and c not in REAL)   # real items: quantity is in the view name
makes = ''.join("call ISH_Make('%s',%d,x%+.1f,y%+.1f)\n" % (VID[k], k, STACK_OFFSET[0], STACK_OFFSET[1]) for k in range(1, NV + 1) if k != V_MAIN1)
f.append('''function ISH_Spawn takes real x,real y returns nothing
local group g
local unit u
local integer v
if ISH_HT==null then
set ISH_HT=InitHashtable()
set ISH_Trig=CreateTrigger()
call TriggerAddAction(ISH_Trig,function ISH_OnSell)
endif
set v=2
loop
exitwhen v>%d
if ISH_Shop[v]!=null then
call RemoveUnit(ISH_Shop[v])
set ISH_Shop[v]=null
endif
set v=v+1
endloop
set g=CreateGroup()
call GroupEnumUnitsInRange(g,x,y,150.,null)
loop
set u=FirstOfGroup(g)
exitwhen u==null
if GetUnitTypeId(u)=='n00P' then
set ISH_Shop[%d]=u
call SaveInteger(ISH_HT,GetHandleId(u),0,%d)
call TriggerRegisterUnitEvent(ISH_Trig,u,EVENT_UNIT_SELL)
endif
call GroupRemoveUnit(g,u)
endloop
call DestroyGroup(g)
set g=null
set u=null
%s%sendfunction''' % (NV, V_MAIN1, V_MAIN1, makes, stocks))
code = '\n'.join(f) + '\n'
a = J.index('\nendglobals'); J2 = J[:a] + '\n' + '\n'.join(g) + J[a:]
a = J2.index('\nendglobals') + len('\nendglobals'); J2 = J2[:a] + '\n' + code + J2[a:]
n_calls = 0
for xy in ("8770.,10560.", "6387.,-8430."):
    pat = re.compile(r"(call SetUnitColor\(CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'n02W',%s,[^\n]*\n)" % re.escape(xy))
    J2, c = pat.subn(lambda m: m.group(1) + 'call ISH_Spawn(%s)\n' % xy, J2); n_calls += c
assert n_calls == 2, n_calls

# ---------- repack (same method as tools/build.py) ----------
new = {'war3map.j': J2.encode('utf-8'), 'Units/HumanUnitFunc.txt': HUF.encode('utf-8'), 'Units/ItemFunc.txt': ITF.encode('utf-8')}
for n in SLKN: new['Units/%s.slk' % n] = SLK[n].text().encode('utf-8')
d = M.data; blocks = list(M.blocks); repl = {}
for nm_, data in new.items():
    bi = M.find(nm_.replace('/', '\\')); assert bi is not None, nm_; repl[bi] = data
def pack_file(data, sector):
    n = (len(data) + sector - 1) // sector; secs = []
    for i in range(n):
        raw = data[i * sector:(i + 1) * sector]; c = b'\x02' + zlib.compress(raw, 9); secs.append(c if len(c) < len(raw) else raw)
    offs = [4 * (n + 1)]
    for s in secs: offs.append(offs[-1] + len(s))
    return struct.pack('<%dI' % (n + 1), *offs) + b''.join(secs)
body = bytearray(); newblocks = []
for bi, (pos, csize, fsize, flags) in enumerate(blocks):
    off = 32 + len(body)
    if bi in repl: blob = pack_file(repl[bi], M.sector); fsize = len(repl[bi]); flags = 0x80000200
    else: blob = d[M.base + pos: M.base + pos + csize]
    body += blob; newblocks.append((off, len(blob), fsize, flags))
htpos = 32 + len(body)
ht_raw = d[M.base + M.header['htpos']: M.base + M.header['htpos'] + len(M.hashes) * 16]
btpos = htpos + len(ht_raw)
bt_enc = encrypt(b''.join(struct.pack('<IIII', *b) for b in newblocks), hash_str('(block table)', 3))
hdr = struct.pack('<4sIIHHIIII', b'MPQ\x1a', 32, btpos + len(bt_enc), 0, M.header['sshift'], htpos, btpos, len(M.hashes), len(newblocks))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
pre = bytearray(d[:M.base])      # HM3W header: add ' Shop' to the map name so it is told apart from the plain map in the list
if pre[:4] == b'HM3W':
    e = pre.index(b'\0', 8); blob = bytes(pre[:e]) + b' Shop' + bytes(pre[e:]); assert blob[-(len(blob) - M.base):].strip(b'\0') == b'' if len(blob) > M.base else True
    pre = bytearray(blob[:M.base] if len(blob) >= M.base else blob + b'\0' * (M.base - len(blob)))
open(OUT, 'wb').write(bytes(pre) + hdr + bytes(body) + ht_raw + bt_enc)
json.dump({'views': {k: {kk: vv for kk, vv in v.items() if kk != 'build'} for k, v in enumerate(views) if v}, 'node_ids': NID, 'slots': slot, 'view_ids': VID},
          open(os.path.join(HERE, 'data', 'layout.json' if LANG == 'en' else 'layout_%s.json' % LANG), 'w'), indent=1, ensure_ascii=False)
print('views', NV, 'node units', len(nodes), 'new units', len(cloned), '->', OUT, os.path.getsize(OUT))
