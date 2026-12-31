# Magic Commander Hub 1.0

Portal pessoal de aprendizado, treino, evolução e produção de decks — sem backend obrigatório.

[**Abrir portal**](https://htmlpreview.github.io/?https://github.com/1lucasmf/magic-chat-game/blob/main/index.html) · [Arquitetura](docs/architecture/ARCHITECTURE.md) · [Roadmap](ROADMAP.md) · [Instruções de trabalho](AGENTS.md) · [Skill Magic Project](skills/magic-project/SKILL.md)

| Módulo | Acesso |
|---|---|
| Academy | [Aprender Commander](apps/academy/index.html) |
| Deck Lab | [Comparar e analisar versões](apps/deck-lab/index.html) |
| Deck Guides | [Pilotagem e pesquisa](apps/deck-guides/index.html) |
| Arena | [Jogo via chat](apps/arena/index.html) · [Escolher decks Commander](apps/arena/poc/commander-lobby.html) · [Arena Web · Duelo contra IA](apps/arena/poc/duel.html) · [POC histórica](apps/arena/poc/index.html) |
| Card Studio | [Oficina de impressão](apps/card-studio/index.html) |
| Performance | [Histórico privado](apps/arena/index.html#performance) |

**Magic Core:** [catálogo](decks/catalog.json), [coleção contextual](core/collection.json), [contratos](core/README.md), [ciclo de vida](docs/workflows/DECK_LIFECYCLE.md). 61 versões, 31 famílias; 16 snapshots EDHPlay pendentes de validação, 45 históricos preservados. Fonte do deck físico a confirmar.

Rodar localmente: `python -m http.server 8000`, navegar para `http://localhost:8000/`. Atualizar projeções: `python tools/build_core.py`.

## Commander Chat v0.6.0 — modo econômico
Plataforma não oficial de jogo e treinamento de Commander pelo chat: adversário experiente, árbitro, coach e decisões manuais. A documentação da plataforma é versionada aqui; as partidas continuam no ChatGPT. Nenhuma afiliação com Wizards of the Coast.

## Jogar
1. Use a skill Commander Chat (ou leia docs/COMMANDER_CHAT_BOOTSTRAP.md com as instruções de projeto).
2. Diga **Vamos jogar Commander.** Confirme configuração, formato, decks e regras antes de iniciar.
3. Escolha meu deck e um adversário (duelo) ou três adversários (mesão), por versão ou sorteio filtrado. Revise a seleção, confirme a proposta antes de abrir mãos. Escolha decks reais registrados ou forneça listas, sem inventar cartas. O padrão de experiência é expert/guided/hint/learning/adaptive, Bracket Livre por padrão, filtro de sorteio opcional.
4. No celular, use o modo econômico (padrão), com mão selecionável em lista, compras ilustradas e detalhes sob demanda. Alternar para imersivo preserva a experiência v0.5.2; clássico continua disponível no desktop. Controles interativos quando disponíveis, texto sempre funciona.

## Organização
- [skills/commander-chat](skills/commander-chat/SKILL.md): fonte da skill, referências, schemas e validador estrutural.
- [decks](decks/README.md): biblioteca versionada; TXT para importar, JSON de inventário, MD para aprender.
- [docs](docs/PROJECT_INSTRUCTIONS.md): instruções de projeto, bootstrap portátil e validação.
- [CHANGELOG](CHANGELOG.md): histórico de evolução.

## Cadastrar decks
Ver [padrão e modelos](decks/README.md). Cada carta preserva nome original e referência verificável, com descrição própria em português. A lista TXT não contém comentários, tokens ou traduções inventadas. Use o validador com Python 3:

    python skills/commander-chat/scripts/validate_deck.py decks/<id>/<versao>/deck.txt --commander "Nome original"

Para múltiplos comandantes, repetir --commander. Exceções de singleton devem ser confirmadas e passadas por --allow-repeat. Valida apenas estrutura e contagem; não prova legalidade, identidade de cor, texto Oracle, Bracket ou cobertura do guia.

## Limites e privacidade
A skill é um protocolo, não um motor de regras independente. Perfis e schemas de configuração/estado mantêm versão 0.3.0. Botões dependem dos recursos da conversa. Não há garantia de isolamento técnico ou persistência privada; ao perder estado, não fabricar continuação. O catálogo histórico contém 45 listas (26 famílias, 16 precons), 42 com verificações registradas no snapshot; os 16 novos registros EDHPlay estão pendentes; guias e Brackets podem estar preliminares. Bracket informativo; validar fontes atuais e legalidade na abertura.
Repositório público: nunca enviar ordens de grimório, mãos ocultas, checkpoints de jogo, segredos ou arquivos privados. Não copiar artes/textos integrais de cartas; referenciar originais e escrever descrições próprias. A skill instalada é uma cópia versionada e precisa ser atualizada explicitamente quando o protocolo mudar.

Regras oficiais: https://magic.wizards.com/en/rules e https://magic.wizards.com/en/formats/commander.

## Cadastro, matchmaking e estatísticas (v0.4)
- Cadastro por lista TXT/MD ou link/nome de comandante no EDHREC Average Deck. Preserve lista e origem verificadas, nenhuma lista inventada.
- Catálogo classifica Bracket, origem (precon, precon_upgraded, custom, edhrec_average), cores, tema, estilo e tags; filtra e sorteia versões elegíveis.
- [Protocolo](skills/commander-chat/references/catalog/matchmaking.md) · [Taxonomia](skills/commander-chat/references/catalog/taxonomy.json) · [Snapshot Bracket](skills/commander-chat/references/catalog/bracket-rules.json).
- [Estatísticas privadas](stats/README.md) — não publicar dados de partida no GitHub.
- Testes locais: python -m unittest discover -s tests -v

## Inventário inicial de decks
Consulte [decks/INVENTARIO.md](decks/INVENTARIO.md) para as famílias, versões e categorias; as listas são preservadas em TXT, prontas para revisão e exportação.

## v0.5 — Lobby, celular e cartas
- [Lobby mobile-first](skills/commander-chat/references/interface/lobby.md) e [miniaturas reais](skills/commander-chat/references/interface/card-visuals.md).
- [Índice compacto](decks/lobby-index.json): gerado do catálogo, revisões de lista e disponibilidade. Usar prepare_lobby.py para resolver escolhas e initialize_match.py para inicializar mão e estado privado após confirmação; não são motor completo de regras.
- Nova conversa: escrever “Vamos jogar Commander” ou mencionar a skill Commander Chat. A experiência interativa depende do cliente; alternativa textual sempre disponível.

### Snapshot da skill

Para empacotar o catálogo público atualizado como fallback sem copiar dados privados:

```bash
python skills/commander-chat/scripts/build_snapshot.py . /caminho/skill/assets/catalog
```

O snapshot contém somente índice e listas TXT com hashes conferidos; o Oracle e as regras ainda devem ser verificados antes da partida.

## v0.5.2 — Mesa mobile
[Protocolo de autonomia e visualização mobile](skills/commander-chat/references/interface/mobile.md): mão inteira, informações neutras, consulta antes da ação, modo clássico em tela ampla. O helper prepare_mobile_view.py confere cobertura e revisão a partir de estado público. Teste real Android ainda necessário. [Estudo ChatGPT Sites](docs/SITES_FEASIBILITY.md) — sem implantação.

## Provas de impressão HTML
- [Fluxo HTML primeiro](docs/PRINT_HTML_WORKFLOW.md) — fonte editável, versionada; PDF somente após aprovação.
- [Thorin V4 · Híbrido H1](https://htmlpreview.github.io/?https://github.com/1lucasmf/magic-chat-game/blob/main/decks/thorin/v4-tesouros/print/hybrid-h1/index.html) — 64 cartas jogáveis não-terreno e peça de exibição.
