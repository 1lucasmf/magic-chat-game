# Smaug — EDHPlay atualizado · 2027-01-01

- Lista principal de 100 cartas informada pelo usuário; sideboard e maybeboard separados. Versão anterior preservada; Oracle, legalidade e bracket pendentes.

# Deck Guides 1.1.0 — consulta por carta · 2027-01-01

- Lista pesquisável por versão online no guia, com consulta sob demanda ao Scryfall, texto em português quando disponível e dicas específicas ou gerais identificadas. Sem afirmar análise individual completa; imagens não são carregadas na lista.

# Cloud Equipado — voo e golpe duplo · 2027-01-01

- Nova versão para teste: entram Iron Man Armor e Fireshrieker; saem Aettir and Priwen e Conformer Shuriken. SOLDIER Military Program mantido. Snapshot anterior preservado; composição física completa e sincronização EDHPlay não confirmadas.

# Commander Chat v0.6.0 — modo econômico e Expert competitivo

- Modo econômico mobile: mão em lista completa selecionável, miniaturas contextuais, deltas e consultas sob demanda. Modo imersivo v0.5.2 e clássico preservados.
- Seleção e pagamento em confirmação única quando inequívocos; comandos compostos respeitam prioridade, gatilhos e pontos de decisão. Expert revisa curva, desenvolvimento, ameaça e interação antes de passar.
- Projeção pública compacta com testes de cobertura, privacidade, diferenças, revisão e combate. Schemas, listas e regras preservados. Consumo de franquia e desafio ainda dependem de partida real; POC Web inalterada.

# Wolverine — Fúria Mutante · 2026-12-31

- Lista aprovada de 100 cartas registrada no catálogo e na coleção como referência para teste, sem afirmar sincronização com EDHPlay ou impressão física.
- Guia ilustrado com mecânicas, exemplos e imagens ampliáveis; Oracle, legalidade e bracket final permanecem pendentes.

# Changelog
## Arena Web 0.7.1 / Hub 1.0.4 — 2026-12-29
- Lobby dos decks Commander registrados: 61 versões/31 famílias e 16 referências online, seleção independente, status, links canônicos e proposta de configuração 0.5.1 para Commander Chat. Não aplica listas reais ao motor original.
- Projeção regenerada por build_core, teste de integridade e navegação no Hub/Arena/POC; regras e listas anteriores preservadas.

## Arena Web 0.7 / Hub 1.0.3 — 2026-12-29
- Duelo tático original de três rotas, 13 tipos de cartas próprias e baralhos de 22; ações alternadas, foco, combate, escudos, dano persistente, descarte, desgaste e resultados.
- Mesa desktop/tablet com ambos os campos, mão, baralhos, cemitério, inspeção, diário, guia local, retomada privada e IA tática Expert/Normal.
- Copilot opt-in com visão reduzida e validação de ação; falhas pausam, sem fallback silencioso; endpoint real pendente de autenticação do proprietário.
- 11 testes novos + 5 históricos aprovados, 100 duelos simulados íntegros e interações verificadas em 1440×900, 1024×768 e 820×1180; menu direto atualizado; POC e Arena anteriores preservadas.

## Hub 1.0.2 — 2026-12-28
- Acesso direto à Arena Web POC no menu inicial, preservando Arena clássica; navegação HTMLPreview usa o resolvedor de URLs compartilhado. Hospedagem Pages e acesso Android ainda pendentes de confirmação.

## Arena Web 0.6.0-poc — 2026-12-28
- Laboratório isolado em `apps/arena/poc/`, com três cartas e ilustrações originais, chat, inspeção ampliada, modo local e navegação mobile.
- Adapter opcional `@microsoft/copilot-sdk` 2.0.16, sucessor do SDK GitHub; modo empty, resposta JSON validada, nenhum fallback silencioso. Sem backend obrigatório ou mudança de cartas/decks.
- Cinco testes Node aprovados; navegador responsivo 390/1360 px testado; runtime SDK instalado e inicializado, autenticação/inferência real pendentes na conta do proprietário.

## Hub 1.0.1 — 2026-12-28
- Corrige URLs dinâmicas e parâmetros de versão para navegação por HTMLPreview; links de guia, Deck Lab e Card Studio mantêm contexto.
- Renderização do Hub e comparação de Cloud verificadas no navegador; testes unitários para links parametrizados.

## Hub 1.0.0 — 2026-12-28
- Portal e entradas dos cinco módulos; Performance transversal.
- Magic Core: 16 snapshots EDHPlay versionados sem trocar ativos históricos; 61 versões/31 famílias. Referência física a confirmar.
- Guias: renderer, estilo e dados estratégicos compartilhados; pesquisa contextual informa pertencimento à lista e limites.
- Deck Lab: comparação por nome/quantidade, lista temporária, exportação e consulta opcional de metadados.
- AGENTS, arquitetura, workflow, roadmap e testes de integração. URLs antigas preservadas. Arena 0.5.2 e Card Studio 1.3.1 mantidos.
## 0.5.2 — Mesa mobile e autonomia (2026-12-23)
- Protocolo separado por apresentação, preservando modo clássico.
- Mão toda consultável, miniaturas e explicações, seleção neutra e ação confirmada.
- Coach guided mobile sem pilotar; árbitro e triggers mantidos.
- Projeção mobile somente de leitura e testes de cobertura; estudo Sites, sem publicação de app.

## 0.5.1 — Bracket como contexto (2026-12-23)
- Lobby Livre por padrão; Bracket selecionado apenas filtra sorteios, escolhas específicas preservadas.
- Removido modo treino/verificado do setup; verificação legal continua obrigatória antes da partida.
- Classificação assistida na revisão, com EDHREC e regras oficiais vigentes; precons intactos.
- Contexto de nível por deck e estatísticas de diferença estimada de Bracket; sem inferir causalidade.

## 0.5.0 – 2026-12-23
- Lobby mobile-first com seleção explícita e por filtros: duelo 1+1 ou mesão 1+3, versões e pilotos independentes; revisão antes de confirmar.
- Índice compacto com catálogo versionado, seleção sem duplicar famílias, modo treino opt-in separado de verified, checks de revisão e hash.
- Inicialização executável de estado privado e mão inicial por embaralhamento real, projeção pública e verificador estrutural inicial; não é motor completo de Magic.
- Miniaturas de cartas originais, explicação PT-BR on demand, visualização responsiva e fallback por texto/link.

## 0.4.3 – 2026-12-23
- 20 fontes EDHREC processadas: 18 versões novas (14 precons e 4 Average Decks B3), 2 duplicatas exatas reutilizadas. Total de 45 listas em 26 famílias, 16 precons.
- Normalização de aliases impressos e cartas de múltiplas faces por Oracle, mantendo a composição e os nomes EDHREC registrados.
- Deduplicação permanente por composição e comandantes: fingerprint independente da ordem do TXT; comparar antes de cadastrar.
- Matchmaking de variantes curadas por origem/Bracket sem aumentar peso de sorteio de uma família; status verified permanece obrigatório.
- Guias PT-BR e classificação estratégica ainda pendentes.

## 0.4.2 – 2026-12-23
- EDHPlay como referência das listas jogadas, EDHREC como fonte prioritária de Average Deck, sinergias e propostas de upgrades; preservar composição e acompanhar versões sem sincronização presumida.
- Sem alteração das listas existentes ou reclassificação automática de origem/Bracket.

## 0.4.1 – 2026-12-23
- Importação inicial de 27 listas de 100 cartas em 13 famílias, versionadas e classificadas por origem, estratégia, cores e mecânicas.
- Catálogo com metadados Oracle, piso de Bracket e referência PT-BR compartilhada; avaliação estratégica e fichas incompletas explicitamente pendentes, sem relaxar critérios de sorteio.
- Listas de terceiros publicadas anonimizadas mediante autorização.
- Contrato do catálogo permanece v0.4.0.

## 0.4.0 – 2026-12-23
- Cadastro por lista e EDHREC Average Deck com fonte e versão; validação estrutural e metadados.
- Bracket com snapshot oficial de 14/12/2026, Game Changers, revisão estratégica e confiança via status.
- Matchmaking por Bracket, origem, tema, cores, estilo, comandante e tags; sorteio de versões ativas, pool vazio explícito.
- Perfis de piloto e taxonomia mecânica independentes da dificuldade.
- Ledger privado e resumo estatístico por deck, oponentes, contexto, estilos e evolução; não publicar resultados.
- Schemas do jogo v0.3.0 preservados, novos contratos catálogo/estatísticas v0.4.0.

## 0.3.1 – 2026-12-23
- Fonte da skill Commander Chat com biblioteca versionada.
- Catálogo, modelos TXT/JSON/MD e ficha original + explicação PT-BR.
- Validador estrutural de deck TXT, sem motor de regras.
- Schemas de protocolo permanecem v0.3.0 por compatibilidade.
- Repositório público: não versionar informações privadas de partida.

## 0.3.0 – 2026-12-23
- Consolidação do protótipo de jogo nativo em contrato reutilizável.
- Configurador antes de qualquer partida, com presets e seleção independente de adversário, coach, lembretes, correções e visualização.
- Papéis distintos, agência manual, gatilhos obrigatórios preservados e pistas graduais.
- Visualização responsiva, ações de texto/botões e controle de revisões.
- Schemas de configuração, estado privado, visão pública, eventos e metadados de decks; cenários de regressão.
- Instruções de projeto, bootstrap portátil e estrutura para versionamento.
- Não inclui motor de regras, listas de decks, instalação ou publicação automática.
## 0.2.0 – protótipo de conversa
- Validação da apresentação com Lucas: mesa, miniaturas, mão selecionável, botões, três papéis.
## 0.1.0 – protótipo de conversa
- Primeira estrutura de visão completa/compacta/tática.
