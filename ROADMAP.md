# Roadmap
## Deck Guides 1.1.0
- Consulta individual e lista da versão online no guia; ampliar e revisar orientações específicas de cada carta e seus contextos.
- Validar consulta no Android e disponibilidade de traduções do Scryfall.
## Commander Chat v0.6.0 — modo econômico
- Protocolo e projeção compacta implementados, modo imersivo preservado; Expert com verificação explícita antes de passar.
- Próximo gate: comparar partida no celular (franquia inicial/final, duração, autonomia, ameaças e interações); não estimar tokens a partir de percentuais de franquia.

## Entrega Hub 1.0 — 28/12/2026
- Fundação: mapa de módulos, AGENTS, README, contratos e ciclo de vida.
- Core: 16 snapshots EDHPlay registrados, versão explícita por contexto; catálogo 61/31. Projeções compartilhadas e validação de hashes.
- Modularização: entradas apps/, guias em renderer único, Deck Lab com comparação/TXT, Arena e Card Studio ligados ao inventário sem mudar suas regras/arte.
- Portal: página inicial responsiva com seis acessos e coleção de 16 decks.
## Arena Web 0.7.1 — lobby de decks salvos
- [Seleção de versões Commander](apps/arena/poc/commander-lobby.html) por ambos os lados, com handoff explícito para o protocolo Commander Chat. Sem execução de regras Commander no motor original.

## Arena Web 0.7 — duelo original e experimento Copilot SDK
- [Confronto de Rotas](apps/arena/poc/duel.html): motor tático original com regras completas desse duelo, interface desktop/tablet, IA local e adaptador Copilot opt-in. Não é motor Commander.
- Gate do 0.7: validar experiência no dispositivo real; testar autenticação, latência e consumo Copilot. Preservar protocolos e decks existentes.
- [Acesso direto pelo Hub](index.html) e [prova de conceito e instruções](apps/arena/poc/README.md), modo visual local e adapter SDK opcional; sem mexer na Arena 0.5.2.
- Próximo gate: autenticar Copilot no computador do proprietário, medir latência/consumo e validar interação no Android. Não promover a partida real até esse aceite.

## Próximas melhorias (não prometer já implementadas)
- Confirmar quais listas estão em sleeves, online e em impressão; associar versão exata a cada prova.
- Verificar Oracle/aliases, comandantes e legalidade dos 16 snapshots e guias carta a carta.
- Expandir Deck Lab com métricas funcionais/curva após validação das respostas da API e revisão de papéis das cartas; recomendações estratégicas somente com evidência.
- Testar a experiência real Android e links HTMLPreview no ambiente do usuário; considerar habilitar hospedagem estática no GitHub Pages.
- Refinar tags e quiz com a taxonomia central, e migrar apenas diretórios que tragam benefício comprovado.
- Performance: registrar partidas reais no ledger privado, validar retomada e estatísticas; não migrar dados privados ao Git.

- Wolverine: validar nomes Oracle e legalidade, importar no EDHPlay e testar a versão proposta antes de confirmar bracket ou impressão.

- Cloud voo/golpe duplo: confirmar composição física completa e validar Oracle, legalidade e bracket após teste.
