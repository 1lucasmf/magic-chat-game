# Fluxo de produção de decks — HTML primeiro

A partir da prova Thorin H1 (27/12/2026), o HTML é o arquivo-mestre do projeto de impressão. O PDF passa a ser apenas uma exportação após aprovação do usuário, nunca a fonte a ser editada.

## Estrutura
- `decks/<deck>/<versão>/deck.txt`: lista de importação, independente do design.
- `decks/<deck>/<versão>/print/<edição-visual>/index.html`: prova navegável e imprimível.
- `cards.js` ou fonte de dados própria: títulos PT/EN, custos, tipo, valores, texto de teste, referência original, classificação visual.
- `art-*.js` ou pasta de ativos: ilustrações próprias aprovadas, versionadas e reutilizadas somente na mesma carta. Não incorporar imagens oficiais de cartas.
- `style.css` e `app.js`: composição, visualização e impressão. Reutilizar o sistema em futuras versões quando apropriado, sem duplicar artes desnecessariamente.
- README da edição: composição, origem dos dados, limitações, parâmetros de impressão e histórico.

## Aprovação
1. Confirmar escopo, lista e exclusões. Preservar os decks e artes aprovados.
2. HTML responsivo: visualização A4 e catálogo individual, busca PT/EN e ampliação clicável. Link para o original no Scryfall ou outra referência verificável, exclusivamente para consulta.
3. Padrão híbrido inicial: aproximadamente 80% Classic (funcional), 15% tratamentos especiais, 5% premium/Signature. Ajustar a necessidade, sem confundir tratamento editorial com raridade oficial.
4. Diferenciar cores de mana, famílias mecânicas e acabamento; símbolos próprios e identificação de não oficial; terreno nunca tem custo no título. Reservar destaque para cartas decisivas.
5. Prova A4 em 100%, 63×88 mm, sangria 2 mm, R3, grade 3×3, guias até extremidades, campos de texto seguros. Verificar carregamento, contagem, detalhes, regras e overflow.
6. Confirmar a política de cartas de teste da Wizards (uso pessoal não comercial, fora de eventos sancionados, sem tentar reproduzir cartas oficiais). Banco de imagens não equivale a autorização para redistribuir. Não publicar cópias oficiais, selos, verso ou arte oficial no repositório. Manter identificação não oficial.
7. Entregar link de prévia e caminho no Git. Não gerar PDF sem pedido/aprovação; quando solicitado, exportar exatamente a edição HTML validada e fazer prova física a 100%.

## Referência
[Thorin V4 — Híbrido H1](../decks/thorin/v4-tesouros/print/hybrid-h1/index.html).
[Política de playtest da Wizards](https://magic.wizards.com/en/news/announcements/proxies-policy-and-communication-2016-01-14) · [Política de conteúdo de fã](https://company.wizards.com/pt-BR/legal/fancontentpolicy).

O documento de impressão consolidado de Radagast V7 continua como referência de qualidade e dimensões. H1 é uma alternativa de acabamento mais familiar e menos ornamentada. Não altera a lista V4 nem os PDFs anteriores.


## Engine 1.0 — oficina compartilhada
A partir da edição de 27/12/2026, use [Oficina de Decks](../print-engine/index.html) para as quatro provas. O motor é único, com catálogo, ícones próprios, variantes de acabamento, editor individual, relatório e paginação. A edição anterior H1 continua intacta. Exportar ajustes JSON para versionar posteriormente; a edição no navegador não grava no Git automaticamente. As quatro listas de jogo não são alteradas. Cloud e Terra são apenas upgrades/peças incluídas; Thorin H1 não reimprime os terrenos; Radagast tem 108 peças. Conferir resumos de regras com a referência original e validar o corte físico antes de imprimir. Teste de integridade: `node print-engine/validate.cjs`. Não gerar PDF até aprovação.

## Engine 1.1 — sistema visual editorial

Referências de linguagem: PipGlyph (editor, pips, ajuste de texto, tipos de carta); os dois modelos comunitários Figma indicados pelo usuário (hierarquia, campos e variantes). Não incorpora os arquivos, código, fontes ou molduras proprietários desses projetos. A implementação utiliza geometrias originais em CSS e SVG, fontes serifadas do sistema e as ilustrações existentes.

- Componentes: título/custo, arte, faixa de tipo, regras e rodapé/poder. Medidas em mm, caixas independentes, contraste e tipografia hierarquizada. Múltiplas opções em linhas separadas.
- Cor de mana determina a paleta; artefatos incolores têm base metálica neutra; terrenos não têm custo no título; básicos usam símbolo de produção em destaque. Multicolor usa tonalidades das cores presentes.
- Acabamentos independentes: clássico, showcase, premium iridescente (simulação digital), assinatura do comandante e básico. Raridade só quando registrada na fonte, sem atribuir raridades oficiais não confirmadas.
- Reuso integral das listas e ilustrações; edição individual, conferência, A4 63 × 88 mm e sangria 2 mm preservadas. Artes horizontais em destaque são contidas para reduzir recorte; não são novas artes verticais.
- Fontes e símbolos não dependem de serviços externos. Conferência visual no navegador e prova física continuam obrigatórias antes da impressão.

## Engine 1.2 — composição rígida para impressão
- Grade fixa dos campos em todas as cartas jogáveis (título 9,2 mm; arte 35 mm; tipo 5,2 mm; regras no espaço restante; rodapé 5,1 mm). Nenhum bloco muda de tamanho pelo conteúdo, inclusive em catálogo e modal.
- Ilustração inteira com contain, sem distorção nem corte adicional. A diferença de proporção é preenchida por extensão suave da própria arte. Imagens que já vieram recortadas não são reconstruídas; não se promete recuperar informação inexistente.
- Variante Arte inteira para ilustrações de retrato, com campos flutuantes nas mesmas posições; escolha editorial, não raridade oficial.
- Ajuste tipográfico em passos de 0,15 pt, até 6,0 pt para regras longas; tamanhos inferiores a 6,8 pt geram aviso na conferência. Se o conteúdo ainda não couber, bloquear a impressão em vez de cortar ou alterar regras.
- Palavras-chave e modificadores de poder/resistência destacados em negrito, sem reescrever o texto e sem modificar símbolos de mana. A cor e a raridade continuam independentes.
- Mantém dados, artes, 63 × 88 mm, sangria 2 mm, nove por A4 e histórico Git. Sem PDF nesta fase.

O acabamento Arte inteira é reservado à proporção de retrato; artes horizontais exibem automaticamente o Showcase, evitando que as caixas encubram o assunto principal.
