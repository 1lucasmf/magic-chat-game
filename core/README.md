# Magic Core
O núcleo é uma camada de contratos e referências; não há segunda biblioteca.
- `decks/catalog.json`: catálogo de versões, metadados, status e fontes.
- Cada `deck_txt`: composição autorizada; cada `manifest_json`: metadados de carta e Oracle ID; `guide_md`: guia específico ou pendência.
- `collection.json`: referências de contexto, não listas duplicadas. Online é o snapshot EDHPlay existente, físico permanece não confirmado até conferência, active é apenas a escolha histórica do matchmaking.
- `catalog.web.js`: projeção gerada para navegador, incluindo lista e IDs inequívocos recuperados dos manifests. Não editar manualmente.
- `magic-core.js`: funções compartilhadas de normalização, parsing, comparação e exportação.
- Regras e taxonomia existentes: `skills/commander-chat/references/catalog/` e `references/engine/`. Catálogo de explicações: `decks/cartas.md` e `decks/cartas/`. Não copiar ou criar fontes concorrentes.
- Dados visualmente específicos: `print-engine/` e provas legadas; os dados de impressão não são evidência de composição de jogo.
Regenerar com `python tools/build_core.py`; validar referências e hashes. As projeções ficam no Git para que o portal estatístico funcione sem backend. Não há confirmação de regras atuais, nem análise semântica de cada carta via IA.
