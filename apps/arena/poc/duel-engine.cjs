(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.ArenaDuel=api;})(globalThis,()=>{
'use strict';
const VERSION=1, MAX_HP=24, LIMIT=16, HAND_LIMIT=8, LANES=['Ponte','Santuário','Fortaleza'];
const cards={
 sentinel:{name:'Sentinela da Aurora',kind:'unit',cost:2,atk:2,hp:4,art:'old0',desc:'Guardião equilibrado. Resiste a duelos e ocupa uma rota.'},
 lantern:{name:'Lanterna do Bosque',kind:'tactic',cost:1,effect:'coreHeal',value:3,art:'old1',desc:'Recupere 3 de vitalidade do seu núcleo (máximo 24).'},
 phoenix:{name:'Ave de Cobre',kind:'unit',cost:4,atk:5,hp:3,art:'old2',desc:'Atacante de impacto alto, mas pouco resistente.'},
 storm:{name:'Vigília da Tempestade',kind:'unit',cost:4,atk:4,hp:5,art:'old3',desc:'Espírito de assalto com boa resistência.'},
 stag:{name:'Cervo de Bronze',kind:'unit',cost:3,atk:3,hp:5,art:'new0',desc:'Defensor robusto dos caminhos do bosque.'},
 archer:{name:'Vigia do Desfiladeiro',kind:'unit',cost:1,atk:2,hp:2,art:'new1',desc:'Ocupa uma rota cedo por pouco foco.'},
 golem:{name:'Colosso de Musgo',kind:'unit',cost:5,atk:3,hp:8,art:'new2',desc:'Unidade de longa duração, ideal para sustentar a frente.'},
 crescent:{name:'Crescente da Fonte',kind:'tactic',cost:2,effect:'unitHeal',value:4,art:'new3',desc:'Recupere até 4 de resistência de uma unidade aliada.'},
 wolf:{name:'Lobo Carmesim',kind:'unit',cost:2,atk:3,hp:2,art:'new4',desc:'Assaltante rápido de custo baixo.'},
 blade:{name:'Lâmina do Trovão',kind:'tactic',cost:2,effect:'damage',value:3,art:'new5',desc:'Cause 3 de dano a uma unidade inimiga escolhida.'},
 knight:{name:'Cavaleiro das Marés',kind:'unit',cost:3,atk:3,hp:4,art:'new6',desc:'Combatente flexível, eficaz contra unidades menores.'},
 comet:{name:'Queda do Cometa',kind:'tactic',cost:4,effect:'damage',value:5,art:'new7',desc:'Cause 5 de dano a uma unidade inimiga escolhida.'},
 ward:{name:'Escudo de Obsidiana',kind:'tactic',cost:1,effect:'shield',value:3,art:'new8',desc:'Conceda 3 de escudo a uma unidade aliada, até 5. Expira na próxima rodada.'}
};
const decks={
 aurora:{name:'Ordem da Aurora',style:'Equilíbrio · proteção e pressão',cards:['sentinel','sentinel','stag','stag','archer','archer','golem','golem','knight','knight','phoenix','phoenix','lantern','lantern','crescent','crescent','ward','ward','blade','blade','comet','comet']},
 tempest:{name:'Vigília da Tempestade',style:'Assalto · dano e agressão',cards:['wolf','wolf','wolf','storm','storm','storm','phoenix','phoenix','archer','archer','knight','knight','sentinel','sentinel','blade','blade','comet','comet','ward','ward','lantern','lantern']}
};
const clone=x=>JSON.parse(JSON.stringify(x));
function seedRng(seed){let n=Number(seed)>>>0;return()=>{n=(n+0x6D2B79F5)>>>0;let t=n;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
function shuffle(arr,rng){const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function add(s,text,side='system'){s.log.push({round:s.round,side,text});if(s.log.length>120)s.log.shift();}
const cname=c=>cards[c.card].name;
function player(deckId,side,rng){const d=decks[deckId];if(!d)throw Error('Baralho desconhecido');return {deckId,hp:MAX_HP,energy:0,actions:0,draw:shuffle(d.cards.map((card,i)=>({id:side+'-'+i,card})),rng),hand:[],field:[null,null,null],discard:[],fatigue:0};}
function draw(s,side,n=1){const p=s.players[side];for(let i=0;i<n;i++){if(!p.draw.length){p.fatigue++;const dmg=1+p.fatigue;p.hp=Math.max(0,p.hp-dmg);add(s,(side===0?'Você':'O adversário')+' sofre '+dmg+' de desgaste por baralho vazio.',side);continue;}const c=p.draw.shift();if(p.hand.length>=HAND_LIMIT){p.discard.push(c);add(s,'Mão cheia: '+cname(c)+' foi ao descarte.',side);}else p.hand.push(c);}}
function decide(s,reason=''){if(s.winner!==null)return true;const [a,b]=s.players;if(a.hp===0||b.hp===0||s.round>LIMIT){let result=a.hp===b.hp?'draw':a.hp>b.hp?0:1;if(s.round>LIMIT&&a.hp===b.hp&&a.hp>0){const durability=p=>p.field.reduce((v,u)=>v+(u?.hp||0),0);const d=durability(a)-durability(b);result=d===0?'draw':d>0?0:1;}
s.winner=result;s.reason=reason||(s.round>LIMIT?'Limite de rodadas':'Núcleo destruído');s.round=Math.min(s.round,LIMIT);add(s,result==='draw'?'Empate.':result===0?'Você venceu!':'O adversário venceu.');return true;}return false;}
function begin(s){s.round++;if(decide(s,'Limite de rodadas'))return;const amount=Math.min(7,3+Math.floor((s.round-1)/2));for(let i=0;i<2;i++){const p=s.players[i];p.energy=amount;p.actions=3;for(const u of p.field)if(u){u.acted=false;u.shield=0;}if(s.round>1)draw(s,i);}
if(decide(s,'Desgaste do baralho'))return;s.turn=(s.first+s.round-1)%2;add(s,'Rodada '+s.round+': '+amount+' de foco e 3 ações para cada lado. '+(s.turn===0?'Você começa.':'O adversário começa.'));}
function create({deck='aurora',opponent='tempest',seed=Date.now(),first=0}={}){if(![0,1].includes(first))throw Error('Iniciativa inválida');const rng=seedRng(seed);const s={version:VERSION,seed:Number(seed)>>>0,round:0,turn:first,first,winner:null,reason:'',players:[player(deck,0,rng),player(opponent,1,rng)],log:[]};for(let i=0;i<2;i++)draw(s,i,5);begin(s);return s;}
function legal(s,side=s.turn){if(s.winner!==null||side!==s.turn)return [];const p=s.players[side],o=s.players[1-side];if(!p.actions)return [];const a=[];const offer=(id,type,label,extra={})=>a.push({id,type,label,...extra});
 for(const c of p.hand){const d=cards[c.card];if(d.cost>p.energy)continue;
 if(d.kind==='unit'){p.field.forEach((u,i)=>{if(!u)offer('deploy:'+c.id+':'+i,'deploy','Posicionar '+d.name+' em '+LANES[i],{cardId:c.id,lane:i});});}
 else if(d.effect==='coreHeal'){if(p.hp<MAX_HP)offer('tactic:'+c.id+':core','tactic','Usar '+d.name+' no núcleo',{cardId:c.id,lane:null});}
 else {const field=d.effect==='damage'?o.field:p.field;field.forEach((u,i)=>{if(u&&(d.effect!=='unitHeal'||u.hp<cards[u.card].hp)&&(d.effect!=='shield'||u.shield<5))offer('tactic:'+c.id+':'+i,'tactic','Usar '+d.name+' em '+cname(u)+' · '+LANES[i],{cardId:c.id,lane:i});});}
 }
 p.field.forEach((u,i)=>{if(u&&!u.acted){offer('attack:'+i,'attack','Atacar pela rota '+LANES[i],{lane:i});if(u.shield<5)offer('fortify:'+i,'fortify','Fortificar '+cname(u),{lane:i});}});
 offer('pass','pass','Encerrar minhas ações');return a;
}
function harm(u,n){const prevented=Math.min(u.shield,n);u.shield-=prevented;u.hp=Math.max(0,u.hp-(n-prevented));}
function removeDead(s,side,lane){const p=s.players[side],u=p.field[lane];if(u&&u.hp===0){p.discard.push({id:u.id,card:u.card});p.field[lane]=null;add(s,cname(u)+' caiu e foi ao cemitério.',side);}}
function advance(s,side){if(decide(s))return;const other=1-side;if(s.players[other].actions>0)s.turn=other;else if(s.players[side].actions>0)s.turn=side;else begin(s);}
function apply(state,actionId,side=state.turn){const found=legal(state,side).find(a=>a.id===actionId);if(!found)throw Error('Ação não permitida no estado atual');const s=clone(state);const p=s.players[side],o=s.players[1-side],actor=side===0?'Você':'Adversário';const a=found;let u,d,c;
 if(a.type==='pass'){p.actions=0;add(s,actor+' encerrou suas ações.',side);}
 else{p.actions--;
 if(a.type==='deploy'||a.type==='tactic'){const idx=p.hand.findIndex(x=>x.id===a.cardId);c=p.hand.splice(idx,1)[0];d=cards[c.card];p.energy-=d.cost;
 if(a.type==='deploy'){p.field[a.lane]={...c,hp:d.hp,shield:0,acted:false};add(s,actor+' posicionou '+d.name+' em '+LANES[a.lane]+'.',side);}
 else{if(d.effect==='coreHeal')p.hp=Math.min(MAX_HP,p.hp+d.value);else if(d.effect==='unitHeal'){u=p.field[a.lane];u.hp=Math.min(cards[u.card].hp,u.hp+d.value);}else if(d.effect==='shield'){u=p.field[a.lane];u.shield=Math.min(5,u.shield+d.value);}else{u=o.field[a.lane];harm(u,d.value);}
 p.discard.push(c);add(s,actor+' usou '+d.name+(a.lane===null?' no núcleo.':' em '+LANES[a.lane]+'.'),side);if(a.lane!==null)removeDead(s,1-side,a.lane);}}
 else if(a.type==='fortify'){u=p.field[a.lane];u.acted=true;u.shield=Math.min(5,u.shield+2);add(s,actor+' fortificou '+cname(u)+' (+2 escudo).',side);}
 else if(a.type==='attack'){u=p.field[a.lane];u.acted=true;const enemy=o.field[a.lane];const power=cards[u.card].atk;
 if(enemy){const counter=cards[enemy.card].atk;harm(enemy,power);harm(u,counter);add(s,cname(u)+' duelou com '+cname(enemy)+' ('+power+' × '+counter+').',side);removeDead(s,side,a.lane);removeDead(s,1-side,a.lane);}
 else{o.hp=Math.max(0,o.hp-power);add(s,cname(u)+' atingiu o núcleo inimigo por '+power+'.',side);}}
 }
 advance(s,side);return s;
}
function agentView(s,side=1){const p=s.players[side],o=s.players[1-side];const publicPlayer=x=>({hp:x.hp,energy:x.energy,actions:x.actions,handCount:x.hand.length,deckCount:x.draw.length,field:x.field.map(u=>u?{name:cname(u),attack:cards[u.card].atk,hp:u.hp,shield:u.shield,acted:u.acted}:null),discard:x.discard.map(c=>cname(c))});return{round:s.round,lanes:LANES,own:publicPlayer(p),enemy:publicPlayer(o),ownHand:p.hand.map(c=>({id:c.id,name:cname(c),cost:cards[c.card].cost,desc:cards[c.card].desc,attack:cards[c.card].atk,hp:cards[c.card].hp})),options:legal(s,side).map(a=>({id:a.id,label:a.label}))};}
function score(s,a,side,expert){const p=s.players[side],o=s.players[1-side],lane=a.lane,own=p.field[lane],enemy=o.field[lane];let value=0;
 if(a.type==='pass')return -8;
 if(a.type==='attack'){const atk=cards[own.card].atk;if(!enemy)return atk*2.2+(atk>=o.hp?1000:0);const kill=atk>=enemy.hp+enemy.shield,die=cards[enemy.card].atk>=own.hp+own.shield;value=atk*0.65+(kill?7:0)-(die?5:0)+(kill?cards[enemy.card].cost:0);if(!kill&&!die)value+=1;}
 if(a.type==='fortify'){value=own.shield<2&&enemy&&cards[enemy.card].atk>=own.hp?4.8:0.3;}
 if(a.type==='deploy'){const c=cards[p.hand.find(x=>x.id===a.cardId).card];value=2.1+c.atk*.75+c.hp*.48-c.cost*.34;if(!enemy)value+=2.8;else if(c.hp>cards[enemy.card].atk)value+=1.4;if(s.round===1)value+=.6;if(!enemy&&p.actions>1&&c.atk>=o.hp)value+=90;}
 if(a.type==='tactic'){const c=cards[p.hand.find(x=>x.id===a.cardId).card];if(c.effect==='coreHeal')value=Math.min(c.value,MAX_HP-p.hp)*(p.hp<=7?2.4:1.25);if(c.effect==='unitHeal')value=Math.min(c.value,cards[own.card].hp-own.hp)*1.15+(enemy?1:0);if(c.effect==='damage'){value=c.value*.8+(c.value>=enemy.hp+enemy.shield?7+cards[enemy.card].cost:0)-c.cost*.5;}if(c.effect==='shield')value=enemy?2.4:0.1;}
 if(expert&&a.type==='attack'&&enemy&&cards[enemy.card].atk>=own.hp+own.shield&&cards[own.card].atk<enemy.hp+enemy.shield)value-=3;
 return value;
}
function choose(s,side=s.turn,difficulty='expert',rng=Math.random){const opts=legal(s,side);if(!opts.length)return null;let best=null,max=-Infinity;for(const a of opts){const v=score(s,a,side,difficulty==='expert')+(difficulty==='normal'?rng()*3:rng()*.12);if(v>max){max=v;best=a;}}return best;}
function validate(s){if(!s||s.version!==VERSION||!Number.isInteger(s.round)||s.round<1||s.round>LIMIT||![0,1].includes(s.turn)||![0,1].includes(s.first)||![null,0,1,'draw'].includes(s.winner)||!Array.isArray(s.players)||s.players.length!==2||!Array.isArray(s.log)||s.log.length>120)throw Error('Estado inválido');
 for(let i=0;i<2;i++){const p=s.players[i],d=decks[p.deckId];if(!d||!Number.isInteger(p.hp)||p.hp<0||p.hp>MAX_HP||!Number.isInteger(p.energy)||p.energy<0||p.energy>7||!Number.isInteger(p.actions)||p.actions<0||p.actions>3||!Number.isInteger(p.fatigue)||p.fatigue<0||!Array.isArray(p.draw)||!Array.isArray(p.hand)||p.hand.length>HAND_LIMIT||!Array.isArray(p.discard)||!Array.isArray(p.field)||p.field.length!==3)throw Error('Zona inválida');
 const all=[...p.draw,...p.hand,...p.discard,...p.field.filter(Boolean)];if(all.length!==d.cards.length||new Set(all.map(c=>c.id)).size!==all.length||all.some(c=>!c||!cards[c.card]||!/^\d+-\d+$/.test(c.id)||!c.id.startsWith(i+'-')||d.cards[Number(c.id.split('-')[1])]!==c.card))throw Error('Integridade das cartas inválida');
 for(const u of p.field.filter(Boolean))if(cards[u.card].kind!=='unit'||!Number.isInteger(u.hp)||u.hp<1||u.hp>cards[u.card].hp||!Number.isInteger(u.shield)||u.shield<0||u.shield>5||typeof u.acted!=='boolean')throw Error('Unidade inválida');
 }if(s.winner===null&&s.players[s.turn].actions===0)throw Error('Vez sem ações');if(s.log.some(l=>!l||!Number.isInteger(l.round)||typeof l.text!=='string'||l.text.length>500||!['system',0,1].includes(l.side)))throw Error('Histórico inválido');return true;}
 return {VERSION,MAX_HP,LIMIT,HAND_LIMIT,LANES,cards,decks,create,legal,apply,choose,agentView,validate,seedRng};
});
