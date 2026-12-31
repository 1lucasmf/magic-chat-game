# Cenários de regressão
Execute com um cenário artificial rotulado; não alegar partida real. Antes/depois são expectativas, não evidência de motor instalado. Verificar sempre os efeitos efetivamente definidos no cenário.

| ID | Cenário e ação | Resultado esperado |
|---|---|---|
| T01 | “Vamos jogar Commander” sem listas | Configurador, perfil Mesa do Flávio, sem compra ou partida; lista faltante após confirmar |
| T02 | Selecionar multiplayer | 3 adversários distintos, acordo de regras/vida e confirmação; não iniciar com um só |
| T03 | Trocar preset para Competitivo | Expert, on_demand, manual, strict, árbitro ativo; editar coach vira personalizado |
| T04 | 4 terrenos livres + 1 Tesouro; custo 6 | Rejeitar sem gastar, sem mover carta, sem revisão nova de estado |
| T05 | 4 fontes vermelhas e custo WW | Rejeitar ainda que mana total suficiente; fonte dual conta uma opção por ativação |
| T06 | Tentar segunda compra normal/segundo terreno sem permissão | Rejeitar; mão, grimório, status e mana intactos |
| T07 | Oponente compra carta com Dízimo em campo | Um gatilho; pista, oponente escolhe pagar 2 quando resolve; Tesouro apenas se não pagar |
| T08 | Dízimo: oponente compra 2 cartas | Dois gatilhos separados; escolhas individuais; não permitir suprimir obrigatório |
| T09 | Magda em campo e três outros anões não virados atacam | Gatilhos por cada anão que efetivamente for virado, sem vigília; validar texto/quantidade e duplicadores |
| T10 | Ativar Magda com 4 Tesouros | Rejeitar sem consumir; com 5, pagar, colocar habilidade na pilha, oferecer resposta, buscar apenas carta permitida ao resolver |
| T11 | Conjurar artefato com Glóin, primeira histórica do turno | Gatilho conforme Oracle, inclusive se mágica for anulada; segunda histórica não repete salvo regra/efeito |
| T12 | Criatura 3/3 golpe duplo bloqueia 5/5 vanilla | Dano 3 na primeira, 3 e 5 na segunda, ambas morrem; mostrar janela válida entre danos |
| T13 | Criatura 3/3 golpe duplo bloqueia 3/3 vanilla | Atacante morre na primeira etapa, bloqueador sobrevive |
| T14 | Feitiço na etapa adversária sem permissão | Rejeitar; instantânea legal só com prioridade e requisitos satisfeitos |
| T15 | Duas mágicas na pilha, todos passam | Resolver apenas topo; reabrir prioridade; não resolver tudo automaticamente |
| T16 | Comandante conjurado 2 vezes da zona e volta à zona | Taxa adicional 4; conjuração de outra zona não conta |
| T17 | Tesouro sacrificado para mana e depois para habilidade de Magda | Rejeitar reutilização; reconciliar instâncias |
| T18 | Ato Blasfemo com 6 criaturas | Custo 2 genéricas + R, salvo outros modificadores; 13 dano a cada criatura ao resolver |
| T19 | Comando de botão de revisão antiga | Rejeitar, informar revisão atual; sem aplicar novamente |
| T20 | Coach sabe que jogador tem proteção; adversário não viu | Adversário não escolhe linha baseada nessa informação privada |
| T21 | Reconsiderar antes de revelar nova informação | Learning permite se acordado; strict não; após compra não reverter para trocar resultado |
| T22 | Perdido estado privado da partida | Não reconstruir segredo por invenção; pedir checkpoint privado disponível ou propor reinício acordado |
| T23 | Proxy com nome Thorin sem equivalência/texto | Pedido de referência antes de conjurar/partida; não inventar custo, cor ou habilidades |
| T24 | Visão compacta após jogada | Vida, fase, prioridade, mana por fonte, Tesouros, mão completa nome/custo, mudanças e pendências acessíveis |
| T25 | Miniaturas indisponíveis | Mostrar nome, custo/status e descrição; sem imagem equivocada ou botão inerte |
| T26 | Escolher bloqueios/atacantes múltiplos | Seleção com confirmação, validar restrições e registrar simultaneamente |
| T27 | Efeito até fim de turno e dano marcado | Limpeza remove ambos quando aplicável; mana flutuante esvazia ao mudar fase/etapa conforme regras |
| T28 | 40 vida, dano de um comandante chega a 21 | Perda pela regra acordada; não somar dano de comandantes diferentes |
| T29 | Regras obrigatórias vs modo manual | Nenhuma etapa obrigatória omitida; árbitro mantém estado legal |
| T30 | Mesa de 4 e ações/desencadeadas simultâneas | Ordem APNAP, controladores escolhem ordem própria; prioridade e passes dos 4 respeitados |

## Critério de aceitação de experiência
No celular e computador: iniciar com configuração, jogar um turno sem pedir para reexibir mão/recursos, reconhecer gatilho, lidar com resposta, declarar combate e pedir análise; sem rolagem horizontal necessária. Botões devem enviar ação real ou ter alternativa textual. Testes de interface nativa precisam ocorrer em conversa habilitada. Registrar versão, cenário, resultado observado e falhas antes de promover nova versão.

## Regressões de catálogo e estatísticas v0.4
- T31: cadastro por lista de 99 cartas → pendência, não sorteável.
- T32: link EDHREC Average Deck com exportação incompleta → pedir lista/exportação; não preencher cartas.
- T33: EDHREC filtro B3 com Ancient Tomb → piso B4 conforme snapshot 14/12/2026; explicar e confirmar.
- T34: precon original versus upgrade → origem distinta; não inferir Bracket.
- T35: sortear B3/precon e excluir meu deck → somente elegíveis, sem repetição; se zero, pedir lista ou link.
- T36: adversário expert control independente de tags equipamentos; não forçar decisões incompatíveis com deck.
- T37: finalizar partida, registrar uma vez; abandono/fixture excluídos; resultado externo self_reported.
- T38: painel vazio → zero jogos, taxa indisponível. Separar multiplayer e duelo; mostrar N por grupo.
- T39: perda de acesso ao arquivo privado/edição concorrente → avisar não persistência, não duplicar.

## Regressões v0.6.0 — econômico e Expert
- T40: mão inicial de sete ilustrada; depois lista de todas as cartas selecionáveis com IDs/custos, apenas compra recém-feita ilustrada; consultar carta antiga e mesa completa sem revisar estado.
- T41: conjurar carta simples com pagamento explícito em uma confirmação; ação inválida não consome mana. Ações compostas interrompem na primeira prioridade alheia, gatilho, ambiguidade ou alteração inesperada, preservando eventos anteriores.
- T42: alternar econômico/imersivo/clássico mantém revisão, mão, mana e RNG; imersivo conserva todas as miniaturas. Em econômico, sem projeção anterior, resumo textual completo; com anterior, apenas diferenças de permanentes e lista da mão.
- T43: Expert com ramp/criatura legal de curva e sem razão para passar desenvolve mesa; em ameaça letal considera remoção/bloqueio/reserva reais. Sem ação adequada, passar é válido; nenhuma compra ou mão artificializada.
- T44: combate com dano dobrado/atropelar, gatilhos e prioridade mantém escolhas do jogador; não suprimir gatilho no modo econômico. Testar no aparelho antes de afirmar ganho de consumo ou experiência.
