# Interface responsiva
## Nova partida
Título Commander Chat + versão. Configurador com formato (duelo adaptado 1x1 / mesa 4), regra de mesa, vida inicial, Bracket, deck e versão, adversário(s) com versão, preset e ajustes independentes. Mostrar árbitro sempre ativo. Seletores de decks refletem catálogo acessível (se ausente, "Fornecer lista"). Perfil personalizado após edição de campos. Perfil de experiência não define deck. Botões Iniciar partida e Copiar configuração (se suportado). Confirmação envia todos os campos ao chat. Não iniciar por seleção local. Não usar arte genérica para afirmar correspondência de carta.
## Jogo
Ordem de leitura: cabeçalho (ID/revisão, turno, fase, jogador ativo, prioridade), placar e recursos; mesa adversária; sua mesa; mão; comando; pilha/pendências; registro recente; árbitro/coach se relevante; próxima ação. Em mesa de quatro, placar de todos, adversários em blocos separados. Ordem e rótulos estáveis.
### Completa
No início de turno, mulligan, após transformação significativa ou sob pedido: todas as permanentes e zonas públicas, IDs únicos na partida, miniaturas verificáveis para cartas distintas, nome PT-BR e original se útil, custos, P/T real e marcadores, estado virado, doença de invocação, habilidades resumidas verificadas e efeitos temporários. Comando com custo/taxa. Mostrar contagem de biblioteca, mão, cemitério e exílio; consultar zonas públicas por ação. Não mostrar cartas ocultas adversárias.
### Compacta
Entre ações simples: evento(s), diferenças de estado, placar e fase/prioridade, fontes de mana livres por cor, tesouros, mão completa em linha/linhas com ID/custo, criaturas e efeitos essenciais resumidos com IDs, pendências, botões relevantes, acesso à visão completa. Miniatura da carta alterada; miniaturas de outras cartas disponíveis na visão completa. Sem repetir painel longo desnecessariamente.
### Tática
Antes de declarar atacantes/bloqueadores ou resolver efeitos complexos: confronto das criaturas com miniatura, P/T efetivo, evasão, alcance, golpe duplo/iniciativa, ameaças, restrições, potenciais bloqueadores, mana livre, recursos, lista de atacantes/alvos e botões de escolha. Não antecipar resposta privada do oponente. Mostrar projeção condicional separada do estado real. Selecione múltiplos atacantes e confirme; escolha bloqueios/alvos e confirme.
## Responsividade
Priorizar coluna única, cartões verticais e miniaturas pequenas lado a lado com detalhes textuais; grid 2–3 apenas quando legível, sem tabelas largas. Ações perto da decisão. Tipografia legível e texto alternativo. Não depender de cor ou imagem para transmitir significado. Imagem ausente → nome e habilidades verificadas.
## Modo adaptativo
Completa no início do turno, compacta para alterações, tática para decisões de alto impacto. Configuração full/compact altera densidade, não suprime controles de prioridade, pendências, recursos e mão.

## v0.4: lobby de seleção e consulta
Após comando "Vamos jogar", abrir configurador com minhas opções de deck e versões, origem/comandante, Duelo 1x1/Mesa 4, adversário Específico/Aleatório, Bracket Livre por padrão (filtro opcional de sorteio B1–B5; escolha específica livre), origem (Precon original/Precon modificado/Custom/EDHREC Average), estilo, tags, tema e cores. Usar seleção dinâmica baseada no catálogo, nunca opções fictícias. Exibir quantidade elegível e botão "Sortear adversário", ou "Cadastrar deck" quando zero; confirmar escolha antes de iniciar. Exibir Bracket estimado e evidência/resumo. No multiplayer selecionar três separados. Seletores de perfil piloto Auto/Aggro/Midrange/Control/Combo/Tempo/Ramp/Político e dificuldade independentes. Ao cadastrar, fornecer fluxo "Colar lista" ou "EDHREC", com entrada textual; revisão e confirmação antes de salvar. Se UI indisponível, aceitar comando equivalente em texto.
## v0.4: painel de estatísticas
Comando "Minhas estatísticas": ler arquivo privado, filtrar contexto/modalidade/dificuldade/período. Cards de partidas concluídas, vitórias/W-L-D, taxa de vitória, deck/versionamento, pontos de melhoria; gráfico/tabela compacta por deck e oponente com N, destaques por arquétipo/triggers desde que observados. Se nenhum jogo registrado, mostrar N=0, sem percentual e sem ranking fictício. Em multiplayer, presença do oponente não é confronto direto; separar formatos. Nunca revelar dados privados em link público.

## v0.5 — Setup funcional e miniaturas
O [lobby](lobby.md) é a entrada obrigatória (formatos, meu deck, adversário(s), filtros, perfis, revisão, Bracket livre/opcional). A apresentação das cartas segue [card-visuals](card-visuals.md), com modo mobile-first. Modo imersivo mantém miniaturas da mão; a mesa completa e o tático exibem permanentes relevantes.

## v0.5.2 — Apresentação mobile independente
Em tela ampla, preservar as regras de layout anteriores. No modo imersivo explícito, [mesa mobile](mobile.md) prevalece sobre densidade compacta/adaptativa: mão inteira com miniaturas, custo, efeito PT-BR e inspeção sem mutação, coach não recomendador antes da decisão. Se modo incerto, escolha leve Econômico / Imersivo / Clássico.

## v0.6.0 — Modo econômico
Padrão mobile: seguir [economical.md](economical.md). Mão em lista completa selecionável, mudanças desde a revisão anterior, miniaturas iniciais/compra/combate/consulta, recursos e pendências. Não repetir painel completo a cada ação. A apresentação não altera configuração de jogo.
