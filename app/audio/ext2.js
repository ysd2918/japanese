const s=require('fs').readFileSync('/home/user/japanese/app/index.html','utf8');
const a=s.indexOf('const ST='),b=s.indexOf('const ROWS=');const {U}=new Function(s.slice(a,b)+';return {U}')();
const m={};const add=(t,r)=>{if(!(t in m))m[t]=r||''};
U.forEach(u=>{u.p.forEach(p=>{add(p[0].replace(/\|/g,''),p[1]);p[0].split('|').forEach(k=>add(k,''))});u.d.forEach(l=>add(l[1],l[2]))});
require('fs').writeFileSync('items2.json',JSON.stringify(m));console.log(Object.keys(m).length);
