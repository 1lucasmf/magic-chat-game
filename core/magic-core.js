(function(root){
 'use strict';
 const normalize=s=>String(s).normalize('NFC').trim().replace(/\s+/g,' ').toLocaleLowerCase('en');
 function tally(rows){const m=new Map();for(const [name,q] of rows){if(!Number.isInteger(q)||q<1||!String(name).trim())throw Error('Linha inválida');const key=normalize(name),old=m.get(key);m.set(key,{name:old?.name||name,count:(old?.count||0)+q});}return m;}
 function parse(text){const rows=[];for(const [i,line] of text.split(/\r?\n/).entries()){if(!line.trim())continue;const m=line.trim().match(/^([1-9]\d*)\s+(.+)$/);if(!m)throw Error('Linha '+(i+1)+' inválida. Use quantidade e nome inglês.');rows.push([m[2],Number(m[1])]);}return rows;}
 function diff(a,b){const x=tally(a),y=tally(b),added=[],removed=[];for(const key of new Set([...x.keys(),...y.keys()])){const old=x.get(key),now=y.get(key),delta=(now?.count||0)-(old?.count||0);if(delta>0)added.push([now.name,delta]);if(delta<0)removed.push([old.name,-delta]);}return {added,removed};}
 const total=rows=>rows.reduce((n,[,q])=>n+q,0);
 function nestedUrl(href){try{const u=new URL(href);if(u.hostname!=='htmlpreview.github.io')return null;const nested=u.search.slice(1);if(!nested.startsWith('https://'))return null;return new URL(nested);}catch{return null;}}
 function queryParam(href,key){const nested=nestedUrl(href);return (nested||new URL(href)).searchParams.get(key);}
 function siteLink(path,href,base){const nested=nestedUrl(href);if(!nested)return new URL(path,base||href).href;const target=new URL(path,nested);return target.pathname.endsWith('.html')?'https://htmlpreview.github.io/?'+target.href:target.href;}
 const api={nestedUrl,queryParam,siteLink,normalize,tally,parse,diff,total,entry:(data,ref)=>data.entries.find(e=>e.ref===ref),profile:(data,key)=>data.profiles.find(p=>p.key===key),ref:r=>r?r.id+'@'+r.version:null,txt:rows=>rows.map(([n,q])=>q+' '+n).join('\n')+'\n'};
 if(typeof module==='object')module.exports=api;else root.MagicCore=api;
})(typeof window==='object'?window:globalThis);
