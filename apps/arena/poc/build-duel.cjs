const fs=require('node:fs');const path=require('node:path');
const dir=__dirname;const read=n=>fs.readFileSync(path.join(dir,n),'utf8');
const old=read('index.html').match(/--sprite:url\((data:image\/webp;base64,[A-Za-z0-9+/=]+)\)/);
if(!old)throw Error('Arte aprovada da POC 0.6 não encontrada');
const style=read('duel-style.css')+'\n:root{--old-art:url('+old[1]+')}\n'+read('duel-art.css');
const html=read('duel-template.html').replace('/*STYLE*/',()=>style).replace('/*ENGINE*/',()=>read('duel-engine.cjs')).replace('/*UI*/',()=>read('duel-ui.js'));
fs.writeFileSync(path.join(dir,'duel.html'),html);
console.log('duel.html gerado');
