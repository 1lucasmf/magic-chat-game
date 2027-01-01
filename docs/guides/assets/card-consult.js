/* Consulta carregada somente ao abrir uma carta; dados de estratégia não são regras. */
(function(root){
'use strict';
const specific={
 'sol ring':['Acelera sua mana incolor.','Normalmente vale baixar cedo: a mana extra ajuda a desenvolver sua mesa.'],
 'swords to plowshares':['Exila uma criatura; o controlador ganha vida igual ao poder dela.','Guarde para uma criatura que esteja impedindo seu plano ou ameaçando vencer; exílio é útil contra recursão e indestrutível.'],
 'chaos warp':['Embaralha uma permanente no grimório do dono, que revela o topo e pode colocá-lo em campo.','Reserve para uma permanente que seu deck não consiga responder facilmente. O resultado pode trazer outra ameaça.'],
 'fireshrieker':['O equipamento dá golpe duplo à criatura equipada.','Equipe quando puder atacar com segurança: duas etapas de dano podem acelerar o dano de comandante. Bloqueio e remoções ainda importam.'],
 'iron man armor':['Ajuda a criatura equipada a atacar pelo ar.','Considere equipar Cloud quando o chão estiver bloqueado; voo não impede bloqueio por voar ou alcance. Confira os demais efeitos e custos na carta.'],
 "chandra's ignition":['A criatura escolhida causa dano igual ao próprio poder às outras criaturas e aos oponentes.','Guarde para quando sua criatura tiver poder suficiente para limpar a mesa ou finalizar. Esse dano não é dano de combate de comandante.'],
 'heroic intervention':['Protege suas permanentes com resistência a magia e indestrutível até o fim do turno.','Deixe mana disponível quando tem uma mesa valiosa e suspeita de remoção ou limpeza. Não impede sacrifício nem reduz resistência.'],
 'blasphemous act':['Causa 13 de dano a cada criatura e pode custar menos com muitas criaturas.','Guarde para recuperar uma mesa desfavorável; confira se suas criaturas sobrevivem ou se você tem proteção.'],
 'rogue\'s passage':['Terreno que produz mana incolor e pode tornar uma criatura imbloqueável neste turno.','Use para fazer uma ameaça grande ou seu comandante conectar; deixe mana para a habilidade.']
};
function guidance(c,deck){
 const exact=specific[(c.name||'').toLowerCase()]; if(exact)return {what:exact[0],play:exact[1],kind:'Orientação específica'};
 const type=(c.type_line||'').toLowerCase(), rules=((c.oracle_text||'')+' '+(c.card_faces||[]).map(f=>f.oracle_text||'').join(' ')).toLowerCase();
 let play='Compare o custo, a mesa e o plano do deck antes de usar; confira as condições e o momento permitidos pelo texto da carta.';
 if(type.includes('land'))play='Avalie se precisa das cores agora e se o terreno entra virado. Terrenos com habilidade útil podem valer mais guardados em campo para o momento certo.';
 else if(/destroy|exile target|counter target/.test(rules))play='Se esta habilidade for uma resposta, avalie guardar para uma ameaça que realmente atrapalhe seu plano. Confira o alvo e o momento permitidos: nem toda remoção pode ser usada no turno adversário.';
 else if(type.includes('instant'))play='Pode haver valor em manter mana aberta e decidir no último momento útil. Confira se a carta exige um alvo e se esperar prejudica seu desenvolvimento.';
 else if(type.includes('equipment'))play='Avalie o custo para conjurar e equipar. Prefira equipar antes de um ataque relevante, sem gastar toda a mana necessária para proteção ou outras jogadas.';
 else if(type.includes('creature'))play='Compare desenvolver uma criatura agora com reservar mana para interação. Se a habilidade depende de ataque ou de outra peça, procure colocá-la quando puder aproveitá-la.';
 else if(/add \{/.test(rules))play='Se ela acelera sua mana, normalmente rende mais cedo; confira custo, cores e condições antes de priorizá-la.';
 else if(type.includes('sorcery'))play='Planeje seu uso na fase principal e compare o ganho imediato com o valor de esperar por mais alvos ou uma mesa melhor.';
 return {what:'Consulte o texto e os tipos abaixo para ver os efeitos e condições da carta.',play:play,kind:'Dica geral por tipo ou efeito — não revisada individualmente'};
}
root.MagicCardConsult={guidance}; if(typeof module==='object')module.exports=root.MagicCardConsult;
})(typeof window==='object'?window:globalThis);
