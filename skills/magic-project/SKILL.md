---
name: magic-project
description: Orquestrar o projeto Magic Commander Hub de Lucas, localizar e reutilizar módulos e versões no GitHub antes de trabalhar. Usar para revisar a arquitetura, evoluir o projeto, organizar decks, importar listas, fazer tuning/upgrades, gerar guias, ensinar Commander, estilizar/produzir cartas, conectar treinamento e estatísticas ou retomar tarefas de Magic em conversas novas.
---

# Magic Project

## Retomar pelo repositório
- Consultar https://github.com/1lucasmf/magic-chat-game no GitHub com a conexão disponível. Ler AGENTS.md e core/modules.json; consultar README.md e ROADMAP.md quando necessário. Não assumir estados de chats anteriores nem que um link lembrado é atual.
- Se o GitHub estiver indisponível, informar a limitação e pedir a lista/arquivo mínimo; não inventar uma versão ou publicar mudanças incertas.
- Para composição de decks, localizar `decks/catalog.json` e `core/collection.json`. Usar o `deck_txt` da referência id@version exata. O contexto online, físico, experimental e ativo matchmaking é distinto. Se a versão física não estiver confirmada, perguntar; nunca inferir a partir da edição visual.
- Consultar `docs/architecture/ARCHITECTURE.md` e `docs/workflows/DECK_LIFECYCLE.md` ao alterar contratos ou criar funcionalidades.

## Encaminhar por intenção
- Academy — regras introdutórias, quiz, recomendações: apps/academy e páginas existentes.
- Deck Lab — importar, comparar, validar, tuning: apps/deck-lab, tools, core, decks. Reutilizar versão idêntica; alteração de lista é nova versão. Preservar original e propor entradas/saídas com justificativa. Bracket não confirmado deve ficar pendente.
- Deck Guides — estratégia, pilotagem e pesquisa: docs/guides/assets/pilot-data.js e renderer compartilhado. Vincular contexto ao deck; distinguir carta existente de recomendação.
- Arena — jogar/treinar: usar também a skill Commander Chat, fonte skills/commander-chat/SKILL.md. Confirmar lobby, versão e regras antes de embaralhar, estado privado e agência de jogador preservados.
- Card Studio — estilo/arte/impressão: print-engine, não criar outro gerador. Preservar artes e provas aprovadas, usar HTML antes do PDF, confirmar lista e escopo da edição (upgrades, deck completo, tokens ou exposição).
- Performance — resultados e aprendizados: stats, armazenamento privado; nunca enviar estados ou resultados privados para GitHub público.

## Entregar evolução sustentável
- Antes de editar, recuperar estado atual, confirmar caminhos e histórico. Não duplicar funcionalidade nem refazer arte só porque uma conversa mudou.
- Atualizar catálogo, ponteiros e documentação quando pertinente; gerar projeções com `python tools/build_core.py`. Rodar testes de contratos e do módulo afetado; não promover verificações pendentes a aprovadas por inferência.
- Registrar versão e mudança no CHANGELOG e informar limitações/decisões. Preservar links históricos, preferir soluções estáticas gratuitas, não criar backend ou API paga sem necessidade.
- Não publicar cartas oficiais integrais, artes protegidas, segredos, mãos, grimórios ordenados, checkpoints ou informações pessoais.
