# Magic Commander Hub — arquitetura 1.0
## Decisão
Monorepo modular estático, sem framework ou backend obrigatório. Núcleo compartilhado de dados e contratos, cinco experiências e Performance transversal. A estrutura original permanece como implementação canônica de cada módulo já existente; apps/ são pontos de entrada, não cópias. A migração física de diretórios não tem benefício suficiente para quebrar links, imports e snapshots.
| Módulo | Entrada | Fonte |
|---|---|---|
| Hub | index.html | apps/hub |
| Academy | apps/academy/index.html | docs_index.html e páginas históricas |
| Deck Lab | apps/deck-lab/index.html | apps/deck-lab + core |
| Deck Guides | apps/deck-guides/index.html | docs/guides/assets (renderer e dados estratégicos únicos) |
| Arena | apps/arena/index.html | skills/commander-chat (protocolo de treino, não motor de jogo) |
| Card Studio | apps/card-studio/index.html | print-engine (provas e editor) |
| Performance | apps/arena/index.html#performance | stats (somente modelo público) |
## Dados
decks/catalog.json -> deck_txt e manifest_json; core/collection.json -> referências id@version por contexto; tools/build_core.py -> core/catalog.web.js + decks/lobby-index.json. Guias e Hub usam as referências online. Arena continua usando o catálogo, com verificações pré-partida. Deck Lab compara qualquer entrada. Studio recebe apenas o identificador da prova visual; prova não equivale a versão de composição física.
## Estado reconciliado
45 registros anteriores preservados. 16 exports existentes de EDHPlay passam a versionar separadamente, total 61 registros/31 famílias. A data 2026-12-28 marca apenas o registro. O TXT continua no caminho original; manifests/guia específico ficam na pasta de versão. Não inventar data de exportação, nem sincronização com EDHPlay. Identidades Oracle por nome exato inequívoco reaproveitadas; demais pendentes. Os quatro decks físicos precisam de conferência com Lucas antes de vincular a uma versão. Os snapshots online têm origem e objetivo B3 informativos e são inelegíveis a seleção automática até revisão. O status pending não é erro nem aprovação; é obrigação de verificar.
## Reuso e compatibilidade
Cards de consulta: identidade, regras e aliases separados de orientação por deck e tratamento visual. Os 17 HTML de guias (16 decks + entrada parametrizada) preservam URLs e delegam ao renderer único. O Deck Lab analisa diferença localmente; curva/tipos dependem de consulta opcional e cobertura Scryfall. Sem afirmar qualidade estratégica por métricas. A navegação estática preserva o portal antigo para a Academy. Links internos relativos funcionam ao servir a raiz; HTMLPreview é uma conveniência externa, não hospedagem própria controlada. Preferir GitHub Pages se habilitado pelo dono; não presumir.
## Acordos de evolução
1. Um commit revisável por mudança lógica; versão por módulo; registrar decisão/documentação.
2. Dados fonte e projeções geradas devem passar testes antes de publicar.
3. Nenhuma reescrita de arte aprovada, lista antiga, nem estado privado.
4. Para dados externos desatualizados, consultar fonte e indicar data/confiança. Nenhuma API paga obrigatória.

## Experimento Arena Web 0.6.0-poc
`apps/arena/poc/` é uma prova isolada de interação e integração SDK, com HTML autônomo e servidor opcional local. A Arena clássica 0.5.2 continua fonte de protocolo; nenhum deck ou contrato central mudou. Cartas/estado sintéticos, não partidas de Magic. O adaptador só executa após opt-in, usa modo empty, não disponibiliza ferramentas e valida reações em uma lista fechada. O gate é a autenticação e teste do proprietário, sem compromisso de hospedagem ou cobrança.

## Arena Web 0.7 — Confronto de Rotas (2026-12-29)
Jogo experimental original de três rotas, separado de Commander Chat 0.5.2 e da POC 0.6. `duel-engine.cjs` é autoridade para ações legais/transições; IA local usa mesa pública e própria mão; `duel-adapter.cjs` reduz o contexto e valida IDs da IA; `server.mjs` mantém endpoints históricos e oferece `/api/duel` opt-in. HTML autônomo gerado por `build-duel.cjs`, fonte separada de UI/estilo/artes. Partidas persistidas apenas no navegador se escolhido. Nenhum contrato central, deck ou dado pessoal mudou. O Hub 1.0.3 direciona o acesso experimental ao novo duelo; URLs anteriores permanecem válidas.

## Arena Web 0.7.1 — lobby de decks versionados
O gerador `tools/build_core.py` produz `apps/arena/poc/commander-lobby.html` a partir do índice e da coleção, contendo apenas metadados e referências aos TXT/manifestos. A configuração de duelo aponta versões explícitas e esquema de lobby 0.5.1; revisão/embaralhamento continuam no fluxo Commander Chat. O motor original e suas listas sintéticas não mudaram. A página está acessível pelo Hub 1.0.4, Arena e lobby visual, sem duplicar listas ou assumir física/legalidade.

## Commander Chat 0.6.0 — apresentação econômica
A Arena de chat ganha apresentação independente (econômico mobile, imersivo v0.5.2, clássico). Projeção pública compacta e diferenças entre revisões; fichas sob demanda; uma confirmação para ações inequívocas. Contratos 0.3.0/0.5.1, decks e POC Web não mudam. O protocolo Expert reforça desenvolvimento, interação e ameaças sem manipular RNG. Medição real no dispositivo permanece pendente.
