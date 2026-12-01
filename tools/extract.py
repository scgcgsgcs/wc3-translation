import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mpq import MPQ

MAP = sys.argv[1]; OUT = sys.argv[2]
m = MPQ(MAP)
names = set()
U = ['UnitData.slk','UnitBalance.slk','UnitUI.slk','UnitWeapons.slk','UnitAbilities.slk','AbilityData.slk','AbilityBuffData.slk','ItemData.slk','UpgradeData.slk','DestructableData.slk','UnitMetaData.slk','AbilityMetaData.slk','UpgradeMetaData.slk','MiscData.txt','MiscGame.txt','UnitGlobalStrings.txt','CommandFunc.txt','CommandStrings.txt','UnitEditorData.txt','ItemFunc.txt','ItemStrings.txt','ItemAbilityFunc.txt','ItemAbilityStrings.txt','CommonAbilityFunc.txt','CommonAbilityStrings.txt','CampaignUnitFunc.txt','CampaignUnitStrings.txt','CampaignAbilityFunc.txt','CampaignAbilityStrings.txt','CampaignUpgradeFunc.txt','CampaignUpgradeStrings.txt']
for race in ['Human','Orc','Undead','NightElf','Neutral']:
    for k in ['Unit','Ability','Upgrade']:
        for t in ['Func','Strings']:
            U.append(race + k + t + '.txt')
for u in U: names.add('Units\\' + u)
names |= {'war3map.j','scripts\\war3map.j','war3map.lua','war3map.wts','war3map.w3u','war3map.w3t','war3map.w3a','war3map.w3b','war3map.w3d','war3map.w3h','war3map.w3q','war3map.w3i','war3map.imp','war3mapSkin.txt','war3mapMisc.txt','war3mapExtra.txt','war3map.wtg','war3map.wct','(listfile)',
          'UI\\WorldEditStrings.txt','UI\\WorldEditGameStrings.txt','UI\\TriggerStrings.txt','UI\\MiscData.txt','UI\\FrameDef\\GlobalStrings.fdf','UI\\war3skins.txt','UI\\SkinMetaData.slk',
          'Doodads\\Doodads.slk','Units\\DestructableData.slk','UI\\TipStrings.txt','UI\\Locale.txt'}
# names referenced inside the script (imports, fdf, toc, txt, ...)
j = m.read('war3map.j') or b''
for s in re.findall(rb'"((?:[^"\\]|\\.)*)"', j):
    s = s.replace(b'\\\\', b'\\')
    if re.search(rb'\.(txt|fdf|toc|slk|j|lua|ai|blp|mdx|mdl|tga|mp3|wav)$', s, re.I):
        try: names.add(s.decode('utf-8'))
        except: pass
found = 0
for n in sorted(names):
    bi = m.find(n)
    if bi is None: continue
    d = m.read(n)
    p = os.path.join(OUT, n.replace('\\', '/'))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not n.lower().endswith(('.blp','.mdx','.mdl','.tga','.mp3','.wav')):
        open(p, 'wb').write(d)
        print(n, len(d))
    found += 1
print('resolved', found, 'of', sum(1 for h in m.hashes if h[4] < 0xFFFFFFFE))
