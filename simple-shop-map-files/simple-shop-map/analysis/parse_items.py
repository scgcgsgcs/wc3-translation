# Reads item data out of the EXTRACTED English map. Hard-coded path RAW below: change it for your machine.
import re, json, sys
RAW='/home/claude/raw_en/Units/'
def parse_func(path):
    items={}; cur=None
    for line in open(path,encoding='utf-8',errors='replace').read().splitlines():
        m=re.match(r'^\[(\w{4})\]\s*$',line)
        if m: cur=m.group(1); items[cur]={}; continue
        if cur and '=' in line:
            k,v=line.split('=',1); items[cur][k]=v
    return items
def parse_slk(path):
    rows={}; cols={}; y=None; x=None
    for line in open(path,encoding='utf-8',errors='replace').read().splitlines():
        if not line.startswith('C;'): continue
        parts=line.split(';')
        for p in parts[1:]:
            if p[0]=='X': x=int(p[1:])
            elif p[0]=='Y': y=int(p[1:])
            elif p[0]=='K':
                v=p[1:]
                if v.startswith('"'): v=v[1:-1]
                else:
                    try: v=float(v) if '.' in v else int(v)
                    except: pass
                rows.setdefault(y,{})[x]=v
    hdr=rows.pop(1)
    out={}
    for y,r in rows.items():
        rec={hdr[x]:v for x,v in r.items() if x in hdr}
        if 'itemID' in rec: out[rec['itemID']]=rec
    return out
if __name__=='__main__':
    f=parse_func(RAW+'ItemFunc.txt'); d=parse_slk(RAW+'ItemData.slk')
    print('ItemFunc entries',len(f),'ItemData rows',len(d))
    print('in both',len(set(f)&set(d)),'func only',len(set(f)-set(d)),'data only',len(set(d)-set(f)))
    from collections import Counter
    print(Counter(r.get('class') for r in d.values()))
    print('with Name',sum(1 for v in f.values() if 'Name' in v),' with Art',sum(1 for v in f.values() if 'Art' in v))
    json.dump({'func':f,'data':d},open('/home/claude/guide/items_raw.json','w'),ensure_ascii=False)
