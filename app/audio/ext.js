const s=require('fs').readFileSync('/home/user/japanese/app/index.html','utf8');
const a=s.indexOf('const ST='),b=s.indexOf('const ROWS=');
const f=new Function(s.slice(a,b)+';return {U,KH,KK}');const {U,KH,KK}=f();
const items=[];const add=(t,r)=>{t=t.replace(/\|/g,'');if(!items.find(x=>x.t===t))items.push({t,r:r||''})};
U.forEach(u=>{u.p.forEach(p=>add(p[0],p[1]));u.d.forEach(l=>add(l[1],l[2]))});
[...KH,...KK].forEach(r=>[...r[0]].forEach(c=>{if(c!=='・')add(c,'')}));
add('こんにちは。今日も一緒にがんばろう！','こんにちは。きょうもいっしょにがんばろう！');
require('fs').writeFileSync('items.json',JSON.stringify(items));console.log(items.length);
