const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('assert');
const root=__dirname;
const context={window:{}};vm.createContext(context);vm.runInContext(fs.readFileSync(path.join(root,'mana.js'),'utf8'),context);
const {valid,glyph}=context.window.MANA;
for(const s of ['W','U','B','R','G','C','T','Q','X','S','E','0','12','2/W','G/U','U/P']){assert(valid(s),s);assert(glyph(s).includes('aria-label'))}
for(const [deck,expected] of Object.entries({thorin:65,cloud:20,terra:24,radagast:108})){
 const legacy=deck==='thorin',dir=legacy?path.resolve(root,'../decks/thorin/v4-tesouros/print/hybrid-h1'):path.join(root,'decks',deck),ctx={window:{THORIN_ART:{},DECK_ART:{}}};vm.createContext(ctx);
 for(const n of fs.readdirSync(dir).filter(n=>n==='cards.js'||/^art-\d+.js$/.test(n)))vm.runInContext(fs.readFileSync(path.join(dir,n),'utf8'),ctx);
 const c=legacy?ctx.window.THORIN_CARDS:ctx.window.DECK_CARDS,a=legacy?ctx.window.THORIN_ART:ctx.window.DECK_ART;
 assert.equal(c.length,expected);assert.equal(Object.keys(a).length,expected);assert.equal(new Set(c.map(x=>x.i)).size,expected);
 for(const x of c){assert(x.title&&x.name);assert(x.type||x.finish==='exhibition');assert(a[x.i]);assert(Buffer.from(a[x.i],'base64').subarray(8,12).toString()==='WEBP');assert(x.family!=='land'||x.cost.length===0);for(const t of [...x.cost,...x.body.flatMap(s=>Array.from(s.matchAll(/\{([^}]+)\}/g),m=>m[1]))])assert(t==='/'||valid(t),deck+' '+x.i+' '+t)}
 console.log(deck,expected+' cards',Math.ceil(expected/9)+' A4 pages','OK');
}
