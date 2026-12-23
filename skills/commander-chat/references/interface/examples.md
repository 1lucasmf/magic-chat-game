# Exemplos de telas — contratos de apresentação
São wireframes sem código de interface proprietário. Ao executar no chat, usar interações nativas suportadas; caso indisponíveis, usar comandos de texto indicados. Estados de exemplo são didáticos e não constituem deck real.

## Configurador
Commander Chat v0.3 · Nova partida
- Formato [Duelo 1x1] [Mesa 4]
- Regras: Commander adaptado / Commander multiplayer, conforme formato; confirmação necessária
- Meu deck [Thorin V4 — localizar lista] · Adversário [Tidus — localizar lista]
- Se 4 jogadores: Adversário 1 / 2 / 3, individualmente
- Bracket [3] · Perfil [Mesa do Flávio | Aprendizado | Competitivo | Personalizado]
- Adversário [Expert] · Coach [Guided] · Lembretes [Hint] · Correções [Learning] · Visualização [Adaptive]
- Árbitro: ativo
- [Iniciar partida] → solicita confirmação da configuração completa, valida listas e regras. [Copiar configuração] → copia JSON quando suportado. Fallback: “Confirmo configuração: ...”.
- Sem listas: “Faltam as listas de Thorin V4 e Tidus. Envie os arquivos ou indique a fonte exata”.

## Completa — estado parcial didático
Partida DEMO · rev 10 · Seu turno 6 · Principal 1 · Prioridade: Jogador
- Jogador: 32 ❤️ · mão 5 · 4 Tesouros.
- Tidus: 34 ❤️ · mão 4 (oculta) · 2 terrenos livres (🔵⚪).
- Adversário: miniaturas de criaturas verificadas com P/T, marcadores, status e habilidades.
- Sua mesa: Magda [C1] · Glóin [C2] · Recrutador [C3], Dízimo [E1]. Cada linha traz miniatura, papel, efeito e status confirmados.
- Mana: 5 terrenos livres (3 🔴, 2 ⚪), 4 Tesouros, até 9 unidades.
- Mão: H1 Animosidade ②🔴, H2 Anel Solar ①, H3 Ato Blasfemo ⑧🔴 (mostrar custo atualizado), H4 Montanha, H5 Amuleto Boros 🔴⚪. Selecione para ver descrição verificada e conjurar.
- Comando: carta e taxa (se versão confirmada).
- Pilha vazia; terreno do turno não utilizado.
- [Baixar H4] [Conjurar H2] [Ativar habilidade] [Ir ao combate] [Ver detalhe] [Passar turno]
O exemplo omite zonas/propriedades não necessárias ao wireframe; não usar como checkpoint ou iniciar jogo completo a partir dele.

## Compacta — após baixar Montanha
DEMO · rev 11 · Principal 1 · Jogador com prioridade
✓ H4 Montanha entra desvirada; terreno do turno utilizado.
Vida Jogador 32 / Tidus 34. Livres: 6 terrenos (4 🔴 2 ⚪); 4 Tesouros; até 10 unidades; mana flutuante 0.
Mesa: C1 Magda, C2 Glóin, C3 Recrutador, E1 Dízimo — sem outras alterações.
Mão: H1 Animosidade ②🔴 · H2 Anel Solar ① · H3 Ato Blasfemo ⑧🔴 (custo efetivo consultar) · H5 Amuleto Boros 🔴⚪.
Pilha: vazia. [Conjurar H2] [Ativar habilidade] [Combate] [Mesa completa].
Não somar 2 do Anel antes de entrar e ser usado.

## Pista de trigger
Adversário compra carta. Árbitro registra pendência, interrompe antes da próxima ação.
“Qual permanente seu reage a essa compra?” [Reconhecer gatilho] [Ver pista] [Ver carta].
Ao responder “Cobro o Dízimo”, lançar gatilho devido; o adversário decide pagar ② quando resolver. Se não pagar, criar um Tesouro. Não oferecer “ignorar” como opção de suprimir um obrigatório. Sem resposta, não avançar.

## Tática
Adversário declarou atacante A1 5/5. Seu C1 3/3 tem golpe duplo. Ambos desvirados antes do combate, sem outras restrições.
Seleção: [Bloquear com C1] [Aceitar 5] [Analisar consequências].
Coach guided: “Vale trocar o anão pela ameaça ou preservar a sinergia?”
Se bloquear: 3 na primeira etapa, ambos ainda vivos; na segunda, C1 causa mais 3 e recebe 5. Nenhuma sobrevivente, sem outros efeitos. Se não bloquear e nada alterar, vida −5.

## Erro legal
“Quero conjurar uma mágica de custo 6” com apenas 4 terrenos livres e 1 Tesouro.
Árbitro: “Mana insuficiente: 5 disponíveis, faltou 1; nenhuma fonte foi consumida.”
[Mão] [Rever pagamento] [Consultar mesa]. Não remover a carta da mão nem incrementar revisão de estado confirmado por ação ilegal.

## Retomar
“Retomar partida XYZ”. Indicar revisão última verificada, configuração e resumo; solicitar checkpoint faltante sem expor dados privados. Botão [Continuar] somente se estado suficiente.
