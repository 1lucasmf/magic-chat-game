# Validação v0.3.1
- Skill: formato e metadados validados pelo validador de skills.
- Script TXT: cinco casos sintéticos executados (100 cartas, comandante faltante, repetição indevida, exceção explícita, linha inválida + total incorreto). Passaram.
- Schemas de configuração e estado são os mesmos da v0.3.0. Não representam um árbitro executável completo.
- Os 30 cenários de jogo estão em skills/commander-chat/references/scenarios.md. Ainda não foram executados em partidas completas.
- Não há decks reais cadastrados; exemplo de ficha não é um deck. Não se afirma conformidade com o importador EDHPlay sem teste.

## v0.4.0
Executados 17 testes unitários (normalização/importação, incompletude, conflito de comandantes, regras de Bracket, filtros, sorteio insuficiente, versão de regra obsoleta, metadata de cartas, schemas e estatísticas/deduplicação). Fixtures sintéticas exclusivamente para teste, sem partidas/decks reais. Testes T31–T39 documentados para execução interativa; integração EDHREC e metadados ao vivo ainda requerem teste de primeiro cadastro real. A consulta EDHREC foi verificada em páginas Average Deck reais, mas o fluxo não garante acesso à exportação integral em toda conversa.
