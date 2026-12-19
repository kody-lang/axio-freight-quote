const fs=require('fs');const h=fs.readFileSync(process.argv[2],'utf8');
const i=h.indexOf('const CO=');let d=0,j=h.indexOf('{',i);let k=j;
for(;k<h.length;k++){if(h[k]==='{')d++;else if(h[k]==='}'){d--;if(!d)break;}}
const CO=eval('('+h.slice(j,k+1)+')');
const out={t:{},j:{}};
for(const[zn,z]of Object.entries(CO.t.zones))out.t[zn]={st:z.counties?'NC':'',counties:z.counties,min:(z.tiers||[]).find(t=>t.tp==='min')};
for(const[st,s]of Object.entries(CO.j.states))for(const[zn,z]of Object.entries(s.zones))out.j[st+'|'+zn]={counties:z.counties,min:(z.tiers||[]).find(t=>t.tp==='min')};
fs.writeFileSync('co.json',JSON.stringify(out,null,1));
console.log(Object.keys(out.t),Object.keys(out.j));
