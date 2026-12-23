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
Importe lista ou Average Deck conforme [protocolo](../skills/commander-chat/references/catalog/matchmaking.md). O catálogo segue [schema](../skills/commander-chat/references/catalog/catalog.schema.json). A tag precon requer comparação com lista oficial original. Não inferir Bracket por origem. A versão ativa de cada deck é a única sorteável; versões antigas seguem acessíveis por escolha explícita.

## Importação inicial (23/12/2026)
Veja [inventário](INVENTARIO.md) e [índice de cartas PT-BR](cartas.md). As 27 listas completas foram preservadas em TXT + manifesto JSON + guia MD. As versões preferenciais não entram automaticamente no sorteio: finalize os guias e a revisão estratégica. O índice compartilhado evita duplicar explicações e referencia cartas originais; fichas com pendência devem ser consultadas antes de jogar.
