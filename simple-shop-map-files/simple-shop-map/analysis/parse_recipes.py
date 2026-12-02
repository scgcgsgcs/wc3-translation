# Extracts recipes from war3map.j of the EXTRACTED English map. Hard-coded path J below: change it for your machine.
# Results were checked by hand (loop quantities such as 2x/5x read from the raw script); data/recipes.json is the source of truth.
import re, json
J=open('/home/claude/raw_en/war3map.j',encoding='utf-8',errors='replace').read().split('\n')
def func_range(name):
    s=next(i for i,l in enumerate(J) if l.startswith('function '+name+' '))
    e=next(i for i in range(s,len(J)) if J[i].startswith('endfunction'))
    return s,e
def has(l): return re.findall(r"UnitHasItemOfTypeBJ\(Get(?:Trigger|Buying)Unit\(\),'(\w{4})'\)==true",l)
def parse_auto(name='Trig_ti05____________uActions'):
    s,e=func_range(name); lines=J[s:e]
    recs=[]
    i=0
    while i<len(lines):
        l=lines[i]
        m=re.search(r"UnitAddItemByIdSwapped\('(\w{4})',GetTriggerUnit\(\)\)",l)
        if m:
            res=m.group(1)
            # walk back to the 'if(' line that opened this block (the nearest line starting with 'if((' containing UnitHasItemOfTypeBJ or GetItemTypeId)
            j=i
            while j>0 and not (lines[j].startswith('if(') and ('UnitHasItemOfTypeBJ' in lines[j] or 'GetItemCharges' in lines[j])): j-=1
            cond=lines[j]
            comps=has(cond)
            removes=re.findall(r"RemoveItem\(GetItemOfTypeFromUnitBJ\(GetTriggerUnit\(\),'(\w{4})'\)\)",'\n'.join(lines[j:i]))
            body='\n'.join(lines[j:i+3])
            msg=re.search(r'\[Message\]:\|r (.*?)"\)',body)
            recs.append(dict(result=res,cond=cond[:300],cond_items=comps,removed=removes,loop=('loop' in '\n'.join(lines[j:i])),msg=msg.group(1) if msg else None,line=s+j+1))
        i+=1
    return recs
if __name__=='__main__':
    r=parse_auto()
    print(len(r),'UnitAddItemByIdSwapped in ti05')
    for x in r: print(x['line'],x['result'],'<=',x['cond_items'],'| removed',x['removed'],'| loop' if x['loop'] else '','|',(x['msg'] or '')[:60])
    json.dump(r,open('/home/claude/guide/auto_raw.json','w'),ensure_ascii=False,indent=1)

def parse_shop(name='Trig_ti02____________uActions'):
    s,e=func_range(name); lines=J[s:e]
    marks=[i for i,l in enumerate(lines) if re.search(r"GetUnitTypeId\(GetSoldUnit\(\)\)==",l) and l.startswith('if(')]
    recs=[]
    for k,i in enumerate(marks):
        j=marks[k+1] if k+1<len(marks) else len(lines)
        blk=lines[i:j]; txt='\n'.join(blk)
        sold=re.findall(r"GetUnitTypeId\(GetSoldUnit\(\)\)==(?:'(\w{4})')",blk[0])
        comps=has(blk[1] if len(blk)>1 else '')
        # first condition line inside the block that contains UnitHasItemOfTypeBJ
        cl=next((l for l in blk if l.startswith('if(') and 'UnitHasItemOfTypeBJ' in l and 'GetSoldUnit' not in l),'')
        comps=has(cl)
        res=re.findall(r"UnitAddItemByIdSwapped\('(\w{4})',GetBuyingUnit\(\)\)",txt)
        rem=re.findall(r"RemoveItem\(GetItemOfTypeFromUnitBJ\(GetBuyingUnit\(\),'(\w{4})'\)\)",txt)
        refund=re.findall(r"AdjustPlayerStateBJ\((\d+),GetOwningPlayer\(GetBuyingUnit\(\)\),PLAYER_STATE_RESOURCE_GOLD\)",txt)
        msgs=re.findall(r'\[Message\]:\|r (.*?)"\)',txt)
        recs.append(dict(sold=sold,cond_items=comps,result=res,removed=rem,refund=refund,msgs=msgs,line=s+i+1,nlines=len(blk)))
    return recs
