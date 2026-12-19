import json,sys,collections
co=json.load(open('co.json'))
ST={'37':'NC','45':'SC','13':'GA','47':'TN','12':'FL','51':'VA'}
appnames=collections.defaultdict(set)
for k,z in co['t'].items():
    for c in z['counties'] or []: appnames['NC' if k!='SC Zone' else 'SC'].add(c.lower())
for k,z in co['j'].items():
    st=k.split('|')[0]
    for c in z['counties'] or []: appnames[st].add(c.lower())
rows=collections.defaultdict(list)
for ln in open(sys.argv[1],encoding='utf-8-sig'):
    p=ln.rstrip('\n').split('|')
    if len(p)<18 or not p[1] or p[9][:2] not in ST: continue
    zip_,cty,tot,part=p[1],p[10],int(p[3] or 0),int(p[16] or 0)
    st=ST[p[9][:2]]
    if cty.endswith(' County'): n=cty[:-7]
    elif cty=='Franklin city' and st=='VA': n='Franklin City'
    elif cty.endswith(' city'): n=cty[:-5]
    else: n=cty
    if st=='FL' and n=='Monroe' and zip_.startswith('330'): n='Florida Keys'
    rows[zip_].append((st,n,part,1 if cty.endswith(' city') else 0))
unmatched=collections.Counter()
for z,l in rows.items():
    for st,n,_,_ in l:
        if st!='SC' and n.lower() not in appnames[st]: unmatched[(st,n)]+=1
print(len(rows),'zips'); print(sorted(unmatched)[:400])
json.dump({z:l for z,l in rows.items()},open('rows.json','w'))
