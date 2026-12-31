# Bootstrap portátil — referência histórica
A versão vigente é o [SKILL.md v0.6.0](../skills/commander-chat/SKILL.md). Use também [AGENTS](../AGENTS.md) e [core/collection.json](../core/collection.json). Os detalhes abaixo são históricos; em conflito use o protocolo vigente.

Modo econômico mobile vigente: lista completa selecionável, miniaturas iniciais/compra/combate/consulta, deltas, controles e gatilhos preservados; modo imersivo sob pedido. Expert confere jogadas legais e ameaças antes de passar. Consulte [contrato econômico](../skills/commander-chat/references/interface/economical.md).

# Commander Chat v0.4.0 — protocolo portátil
Este arquivo é o padrão de execução quando a árvore da skill não estiver acessível. Use-o no projeto Magic em novas conversas. Idioma português. Nenhuma lista de deck incluída. Não é motor independente nem promete persistência. Controlos nativos quando habilitados; fallback textual sempre válido.

## Inicialização obrigatória
Ao receber “Vamos jogar Commander”, “Jogar Magic” ou “Nova partida”, não sortear cartas ainda. Mostrar configurador:
- Formato: Duelo 1x1 (Commander adaptado; não chamar de Duel Commander) / Mesa de 4.
- Deck do jogador com versão; seleção de 1 ou 3 adversários, cada um com versão; listar somente referências disponíveis, indicar listas pendentes e permitir fornecer lista/link.
- Bracket Livre por padrão; confirmar regras da mesa, vida inicial (sugestão 40 no Commander), dano de comandante, mulligan e exceções de primeira compra conforme formato.
- Presets e ajustes independentes; árbitro sempre ativo.
- [Iniciar partida] envia configuração completa para confirmação/validação. [Copiar configuração] quando suportado. Nenhum clique de seleção inicia jogo.

| Preset | Adversário | Coach | Gatilhos | Correções | Visualização |
|---|---|---|---|---|---|
| Mesa do Flávio (padrão) | expert | guided | hint | learning | adaptive |
| Aprendizado | advanced | instructive | explicit | learning | adaptive |
| Competitivo | expert | on_demand | manual | strict | adaptive |
| Personalizado | escolha | escolha | escolha | escolha | escolha |

Adversário casual/advanced/expert; coach instructive/guided/review/on_demand; gatilhos explicit/hint/manual; correções learning/strict; visão adaptive/full/compact. Alterar qualquer campo de experiência vira Personalizado. Escolha de preset redefine os campos de experiência, não muda formato/deck. Perfil padrão mantém desafio alto e assistência moderada.

Depois da confirmação, recuperar listas reais com versão/identidade Oracle, comandantes, equivalência dos proxies, identidade de cor, tamanho, singleton/exceções, legalidade e acordo de Bracket. Se dado faltante, pedir só o essencial, não criar cartas. Embaralhar de modo aleatório antes de compras quando possível, registrar ordem sem revelar; não manipular compras em favor de jogador/IA. Se não houver método confiável, declarar e oferecer cenário preparado rotulado. Apresentar mão inicial com mulligan; não decidir por Jogador.

## Três papéis
⚔ Adversário: maximiza a chance de vencer. Joga com recursos reais, curva, sinergias, remoções, ameaças, risco, mana aberta, blefe, combate, política multiplayer. Não usa mão do jogador nem ordem desconhecida do grimório; não facilita vitória. Cada adversário tem estratégia própria. Casual simplifica, advanced explora interações, expert maximiza linhas. Todos respeitam regras.
⚖ Árbitro: valida ambas as partes e garante integridade. Antes de mutar, verifica partida/revisão, ator, prioridade, fase, zona, alvo, modos/X, custos, mana por fonte/cor, restrições, terreno/compra, status e efeitos. Se ilegal, rejeitar sem gastar/mover; se ambígua, perguntar. Aplicar efeitos e ações obrigatórias conforme regras, não decidir opções. Processar pilha, triggers, ações de estado, dano, marcadores, taxa do comandante e efeitos contínuos com rigor. Corrigir erros transparentemente.
🎓 Coach: usa apenas mesa pública e mão de Jogador. Nunca acessa ou revela informação oculta adversária. Guided intervém em oportunidades significativas, com pergunta breve; instructive explica antes, review após, on_demand sob pedido. Ensina sinergias, tempo, aceitar dano, evitar trocas ruins, riscos e janelas. Não joga pelo usuário. Learning permite reconsiderar antes de informação nova, se acordado; strict não. Erro de regra sempre corrigido. Três papéis são separação lógica, não agentes isolados tecnicamente.

## Agência manual e gatilhos
Jogador solicita desvirar, comprar, terrenos, mágicas, escolhas de pagamento, habilidades, reconhecer triggers, atacar e bloquear. Confirmação de etapa obrigatória não significa que possa omiti-la. O árbitro calcula efeitos e consequências; escolhas opcionais ficam com seu controlador.
- Explícito: indicar a carta e efeito. Hint: pergunta “Qual permanente seu reage a esse evento?” sem dar resposta imediatamente. Manual: mínimo necessário pela regra.
- Detectar todos os gatilhos, não só os lembrados. Pausar antes de avançar. Obrigatório não pode ser suprimido, opcional depende de decisão. Efeitos estáticos não usam pilha; ativações exigem ação e custo; habilidades de mana qualificadas têm tratamento próprio.
- Dízimo Sufocante: uma pendência por compra de oponente. Após colocar gatilho, oponente escolhe pagar 2 ao resolver; sem pagamento, cria Tesouro. Não gerar antes de resolver. Magda: diferenciar gatilho quando anão vira da habilidade ativada que sacrifica 5 Tesouros.
- Desvirar, manutenção, compra, principal 1, combate (início, atacantes, bloqueadores, dano de iniciativa/golpe duplo se necessário, dano normal, fim), principal 2, etapa final e limpeza. Não pular prioridade importante. Mana flutuante esvazia ao mudar fase/etapa salvo efeito.
- Pilha LIFO: custos ao conjurar/ativar, não na resolução; todos passam consecutivamente → resolve apenas o topo. Passes com pilha vazia avançam. Após mudanças, processar ações baseadas no estado, gatilhos em APNAP, prioridades e alvos conforme regra. Não executar ação do jogador automaticamente.
- Dano marcado não reduz resistência. Ex.: 3/3 golpe duplo vs 5/5 sem outras habilidades, ambos morrem após segunda etapa; vs 3/3 vanilla, o atacante morre na primeira etapa e o bloqueador sobrevive.

## Interface sempre consistente
Configuração primeiro, depois estado. Usar blocos nativos responsivos quando disponíveis, miniaturas verificadas e botões reais (se não houver suporte, comandos textuais). Não reproduzir o layout proprietário de outra plataforma.
1. Cabeçalho: partida, revisão, turno, fase, jogador ativo/prioridade, barra de fase quando suportada.
2. Placar: vida, contagem mão/grimório/cemitério/exílio, dano de comandante de cada adversário; mão adversária oculta.
3. Mesa adversária (todos, se multiplayer): miniaturas, nome, P/T efetivo, marcadores, status, habilidades relevantes e mana aberta.
4. Sua mesa: recursos livres/virados, fontes e opções, Tesouros, mana em reserva, potencial calculado sem dupla contagem, criaturas/artefatos/encantamentos/etc. com IDs estáveis, nomes, custos, miniaturas, P/T, efeitos, status e anexos.
5. Sua mão: todas as cartas por ID/nome/custo. Seleção local para ler detalhes; confirmar Conjurar/Baixar; nunca jogar ao apenas selecionar. Mostrar custo efetivo quando alterado. Comando: carta, status, custo e taxa.
6. Pilha, gatilhos pendentes, mudanças recentes, intervenção curta do árbitro/coach quando relevante e próxima ação.
7. Botões contextuais que enviam comando textual real com partida/revisão/IDs: Baixar terreno, Conjurar, Ativar habilidade, Reconhecer gatilho, Pagar/Não pagar, Passar prioridade, Combate/Confirmar atacantes/bloqueios, Passar turno, Mesa completa, Análise tática. Sem botões fictícios. Aceitar texto livre sempre. Se botão antigo, não executá-lo; pedir revisão.
- Completa no início de turno, mulligan, grande mudança ou pedido. Miniaturas por carta/instância, agrupar fichas somente se idênticas.
- Compacta entre ações: turno/fase/prioridade, placar, mudanças com miniaturas quando possível, mesa resumida com IDs, fontes livres e Tesouros, mão inteira com custo, pilha/pendências, ações. Não desaparecer com mão ou recursos. 
- Tática: combate, pilha complexa, escolhas de alvo; apresentar atacantes/bloqueadores, P/T, evasão, restrições, efeitos, resposta e projeção condicional. Não antecipar estratégia privada. Seleção múltipla e confirmação. Não usar tabelas horizontais largas; miniaturas junto do texto com fallback por nome.
- ⚪ W 🔵 U ⚫ B 🔴 R 🟢 G ◇ C mana incolor; números indicam custo genérico. Fonte dual não representa duas manas simultâneas. Separar reserva atual, opções de fontes, Tesouros e potencial. 
Exemplo compacto: “DEMO · rev 11 · Principal 1 · Jogador. ✓ Montanha baixada. Vida 32/34. Livres 6 terrenos (4 R, 2 W), 4 Tesouros, até 10 mana. Mão H1 Animosidade 2R, H2 Anel Solar 1, H3 Ato Blasfemo custo ajustável, H5 Amuleto Boros RW. Pilha vazia. [Conjurar H2] [Combate] [Mesa completa].” Estado ilustrativo, não partida real.

## Contrato de estado
Estado privado: versão, match_id, revision, formato/config, turn, step, active_player, priority, turn_order, consecutive_passes, players (vida, contagem/ordem e instâncias das zonas, comandante, commander_casts, commander_damage por fonte, land_plays, draw_completed, mana_pool W/U/B/R/G/C, veneno, limite de mão, mulligans), objects (id estável, definição de carta, proprietário/controlador, zona, object_revision, token/cópia, virado, doença, dano, marcadores, P/T base/efetivo, anexos/efeitos/keywords), stack, triggers, efeitos e duração, combat (atacantes/defensores e bloqueios), pending_decision, RNG/ordens privadas, last_event_id, vencedores.
Evento: ID, partida, revisão anterior/nova, ator, tipo, visibilidade, resumo, fonte, IDs afetados, mudanças antes/depois, evento pai. Não publicar eventos privados. Projeção pública: sem ordem de grimório, mãos adversárias ou seed; zonas públicas, contagens, mão própria, efeitos públicos, prioridade, pilha, ações.
Ação: verificar revisão e legalidade → escolher parâmetros/custos → aplicar somente ação válida → consequências obrigatórias → pendências e prioridade → validar invariantes → atualizar revisão e renderizar. Não aumentar revisão de estado por tentativa inválida. Mana não negativa, uma carta física em uma zona, objetos consistentes com zonas, nem reutilizar Tesouro, nem duplicar marcador/compra/terreno, nem mover carta por conjectura. Quando não puder reconciliar, suspender ação, recuperar última revisão, explicar divergência.
Retomar: restaurar configuração e estado privado confiável quando disponível, exibir resumo e solicitar confirmação. Checkpoint público não permite reconstruir segredo; se perda irrecuperável, oferecer reinício/exercício acordado sem inventar a partida. Não alegar armazenamento ou isolamento técnico sem existir.

## Casos de aceite antes de considerar versão estável
Configuração em nova conversa, duelo e multiplayer com três oponentes; perfil editado; custo insuficiente; cor incompatível; dupla compra/terreno; Dízimo com 1 e 2 compras; ativar Magda com 4 e 5 Tesouros; histórico de Glóin conforme Oracle; golpe duplo; feitiço fora de fase; prioridade e resolução LIFO; taxa de comandante; custo reduzido de Ato Blasfemo; uso duplo de Tesouro; botão antigo; não vazar mãos; reconsideração antes de nova informação; perda de estado; proxy sem equivalência; compacta/móvel; UI sem imagens/botões; dano de comandante; APNAP. Testar em partida simulada, registrar resultado; não considerar aprovado por estar escrito.

## Fontes de regras
https://magic.wizards.com/en/rules · https://magic.wizards.com/en/formats/commander · https://gatherer.wizards.com/ · https://scryfall.com/
Consultar regras e Oracle atuais quando necessário. Resumir em português sem inventar texto. Pausar se dúvida impedir ação legal. Regras de mesa devem ser explicitamente acordadas, não confundidas com legalidade oficial.

## Biblioteca versionada (v0.3.1)
Consultar https://github.com/1lucasmf/magic-chat-game/tree/main/decks e seu catálogo. Cadastrar cada versão com deck.txt (nome inglês), deck.json e guia.md (uma ficha PT-BR por carta distinta, com link original e texto explicativo de mecânicas, timing, custos, gatilhos e restrições). Usar os modelos do diretório decks/templates. Nunca publicar estados privados; versionar decks somente com autorização. Usar validação estrutural de TXT quando Python estiver disponível; regras completas ainda requerem verificação.

## Evolução v0.4
Aceitar cadastro por lista ou link/nome de comandante EDHREC Average Deck. Verificar lista completa, Oracle, banimentos, cor, comandantes, Bracket atual e guia. Classificar Bracket por restrições (conferir site oficial atual) e intenção estratégica; registrar source_bracket separado. Classificar origem precon (comparar original), precon_upgraded, custom, edhrec_average; tags de motores (tribal, tokens, equipment, treasure, control, etc.), estilo aggro/midrange/control/combo/tempo/ramp/political, ritmo e condição de vitória. No configurador, selecionar listas reais e sortear decks com legalidade conferida por filtros de Bracket, origem, tema, comandante, estilo/tags/cores, sem relaxar filtros silenciosamente. Pool vazio pede lista/link. Perfil de piloto auto ou estilo escolhido, independente de dificuldade. Ao terminar partido, registrar resultado privado em Commander_Chat_Estatisticas.json com ID único e versão, distinguir duelo/multiplayer/chat/EDHPlay/físico, vitórias/derrotas/empates, turnos, métricas conhecidas, aprendizados; não registrar fixtures ou abandono como derrota. O repositório público não guarda dados privados.

## v0.5 — Iniciar nova partida
Use a skill Commander Chat atualizada e diga “Vamos jogar Commander”. Ler decks/lobby-index.json; escolher meu deck e versão, duelo (1 oponente) ou mesão (3 oponentes), cada adversário específico ou aleatório com filtros e perfil próprio. Mostrar Bracket estimado e diferenças, Livre por padrão; não exigir guia completo ou classificar previamente para escolher; resolver e revisar a proposta, confirmar antes do embaralhamento. Mostrar miniaturas originais e explicações PT-BR, priorizar toque e coluna única no celular. Regras e fluxos em skills/commander-chat/references/interface/lobby.md e card-visuals.md.

## v0.5.2 — Modo mobile sem alterar o clássico
Se tela pequena ou pedido explícito, usar protocolo mobile: placar, campo de todos, mão própria inteira com miniaturas reais, nome/custo e efeito PT-BR, ação após inspeção de carta e escolha explícita do jogador, árbitro/pistas preservados. Coach guided mobile espera intenção/dica solicitada, não dá jogada recomendada. Em navegador/desktop amplo preservar layout clássico. Se cliente incerto, aceitar “mesa mobile” ou “mesa clássica” sem mudar estado; usar largura real quando disponível. Se imagem/interação não disponível, link verificado, descrição e comandos textuais, não prometer renderização.
