# Biblioteca versionada de decks
A fonte principal de importação é **deck.txt**, com os nomes originais em inglês. O guia de pilotagem é **guia.md**, com descrição de cada carta em português e referência para sua versão original. O inventário **deck.json** registra versão, fonte, comandante(s), Oracle ID, equivalências e status.
Cada nova versão terá sua própria pasta; não sobrescrever versões históricas.

    decks/
      catalog.json
      templates/
      examples/
      <id-do-deck>/
        <versao>/
          deck.txt
          deck.json
          guia.md

## Como importar
1. Copiar a lista real do EDHPlay ou de uma fonte autorizada. Especificar versão e comandante(s).
2. Normalizar apenas nomes para a identidade original verificada; manter quantidades. TXT: uma linha "1 Nome original" por carta distinta; comandante(s) primeiro, sem cabeçalhos. O importador pode exigir seleção manual da zona de comando. Fichas ficam fora das 100.
3. Verificar estrutura pelo script, verificar legalidade, cor, exceções, texto Oracle atual, associação exata de proxies e acordo de Bracket. Sem lista ou fonte confirmada, deixar pending. Não criar cartas.
4. Registrar metadados em deck.json conforme [schema](../skills/commander-chat/references/deck.schema.json), e em guia.md uma ficha por nome distinto (incluindo terrenos). Usar os modelos. Cobertura e quantidades devem coincidir com TXT. Informar nome PT oficial apenas se confirmado, origem da imagem/edição, custo, tipo, P/T, descrição própria em PT-BR de todas as habilidades, triggers e timing, custos, escolhas, restrições e sinergias. Não reproduzir arte/texto integral; usar link para consultar a carta original/Oracle.
5. Atualizar catalog.json com id, versão, status, comandante(s) e caminhos para os três arquivos. Publicar apenas dados que o dono autorizou.
6. Uma lista só é verified após todas as verificações. Exemplos e templates não são decks jogáveis.
## Exemplos
- [Ficha ilustrativa de Sol Ring](examples/sol-ring.md) (somente exemplo de registro; não compõe lista).
- [Modelo do guia](templates/guia.md).
- [Modelo de metadados](templates/deck.json).
- [Modelo TXT](templates/deck.txt).

## v0.4 — Cadastro e filtros
Importe lista ou Average Deck conforme [protocolo](../skills/commander-chat/references/catalog/matchmaking.md). O catálogo segue [schema](../skills/commander-chat/references/catalog/catalog.schema.json). A tag precon requer comparação com lista oficial original. Não inferir Bracket por origem. A versão ativa é preferida. Com filtro explícito de origem ou Bracket, versões curadas (`source_filters.matchmaking_preferred`) podem ser elegíveis, desde que verified; sortear uma família apenas uma vez. Versões históricas não curadas só por escolha explícita.

## Importação inicial (23/12/2026)
Veja [inventário](INVENTARIO.md) e [índice de cartas PT-BR](cartas.md). As 27 listas completas foram preservadas em TXT + manifesto JSON + guia MD. As versões preferenciais não entram automaticamente no sorteio: finalize os guias e a revisão estratégica. O índice compartilhado evita duplicar explicações e referencia cartas originais; fichas com pendência devem ser consultadas antes de jogar.

## Fontes prioritárias e sincronização
- **EDHPlay** é a referência operacional para os decks que o jogador usa em partidas online com amigos. Ao receber uma exportação ou colagem do EDHPlay, preservar a composição exatamente (comandantes, nomes e quantidades), salvo normalização de identidade Oracle comprovada. Versões existentes não são substituídas por sugestões do EDHREC. Se houver diferenças entre versões, mostrar o diff e pedir confirmação antes de promover a nova versão.
- **EDHREC** é a referência prioritária de construção, pesquisa de sinergias e upgrades. Para novo comandante sem lista, importar o Average Deck real de 100 cartas, registrando URL pública, filtros e data. Ajustes sugeridos a partir do EDHREC são propostas separadas até confirmação; não rotular uma lista ajustada como Average Deck original.
- **Wizards/Oracle e Scryfall** servem para conferir identidade, texto, legalidade e regras atuais, não para mudar a composição do deck. Preservar links para cartas originais e explicações em português. A classificação de Bracket permanece independente da plataforma.
- Manter o catálogo GitHub como histórico versionado e cópia das listas autorizadas. Registrar fonte original e data de captura nas importações futuras; não atribuir retrospectivamente EDHPlay/EDHREC às listas antigas sem evidência. Se um link/exportação não estiver disponível, solicitar a lista ao jogador. Não presumir integração, acesso à conta ou sincronização automática com EDHPlay.

## Importação EDHREC e prevenção de duplicatas
[Registro da importação](IMPORTACAO_EDHREC_2026-12-23.md): 20 listas recuperadas, 18 novas, duas idênticas reutilizadas. Antes de cadastrar, execute `scripts/compare_decks.py` após normalizar nomes/aliases Oracle confirmados. Compare composição (quantidade de cada carta) e comandantes, ignorando a ordem. Igualdade exata: reutilize a versão e anexe a nova evidência de fonte; mesmas cartas com outra zona de comando: alternativa de pilotagem, não duplicação física; mesmo comandante e lista diferente: variante da mesma família. Nunca misture versões.

## Hub 1.0 — Contexto e projeções
A composição é referenciada por `deck_txt` no catálogo. As 16 listas EDHPlay originais permanecem em `lucas-edhplay-b3/`; seus manifests e guias versionados ficam nas pastas das famílias, sem duplicar TXT. Veja [coleção contextual](../core/collection.json). `active` não é a versão física. Após edição autorizada, execute `python tools/build_core.py`.
