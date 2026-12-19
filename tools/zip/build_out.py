import json,collections
co=json.load(open('co.json'))
tn=set(c.lower() for k,z in co['j'].items() if k.startswith('TN') for c in z['counties'])
rows=json.load(open('rows.json'))
names=collections.defaultdict(list); idx={}; cities=collections.defaultdict(set); counties=collections.defaultdict(set)
for z,l in rows.items():
    for st,n,_,isc in l: (cities if isc else counties)[st].add(n)
out={}; dropped=0; multi=0
for z in sorted(rows):
    l=rows[z]; tot=sum(p for *_,p,_ in [(r[0],r[1],r[2],r[3]) for r in l]) or 1
    parts=[]
    for st,n,part,_ in sorted(l,key=lambda r:-r[2]):
        if st=='VA' and n=='Franklin' : pass
        share=part/tot
        if share<0.05 and parts: dropped+=1; continue
        parts.append((st,n))
    sts={st for st,_ in parts}
    enc=[]
    for st,n in parts:
        key=(st,n)
        if key not in idx: idx[key]=len(names[st]); names[st].append(n)
        enc.append(st+str(idx[key]) if len(sts)>1 else str(idx[key]))
    out[z]=(list(sts)[0]+':' if len(sts)==1 else '*:')+','.join(enc)
    if len(parts)>1: multi+=1
json.dump({'v':1,'src':'US Census 2020 ZCTA-County; parts <5% of ZIP land dropped','c':names,'ci':{st:sorted(v-counties[st]) for st,v in cities.items() if v-counties[st]},'z':out},open('zip-county.json','w'),separators=(',',':'))
print(len(out),'zips',multi,'multi-county',dropped,'slivers dropped')
