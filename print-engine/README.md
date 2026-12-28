# Oficina de decks — Engine 1.0

Fonte HTML de composição e edição, independente da lista de jogo. Preserva as edições anteriores e não produz PDF automaticamente.

## Abrir
- `index.html?deck=thorin` — 64 cartas sem terrenos + 1 exposição; 8 folhas.
- `index.html?deck=cloud` — 19 upgrades + comandante; 3 folhas.
- `index.html?deck=terra` — 23 upgrades + 1 peça de exposição; 3 folhas.
- `index.html?deck=radagast` — 100 cartas + 1 exposição + 7 fichas; 12 folhas.

O HTML não utiliza fetch, CDN de fontes ou APIs externas para renderizar: scripts de dados e artes WebP acompanham o repositório. Thorin usa os dados e ativos já versionados de H1 sem duplicá-los. As demais imagens são extraídas das provas personalizadas anteriores, não de cartas oficiais. A peça de exibição de Terra é mantida como tal; não é uma carta jogável. A classificação de raridade oficial só aparece quando consta no material de origem; acabamento é editorial e separado da cor. As regras traduzidas/resumidas são recuperadas dos arquivos anteriores e exigem conferência com a referência original; não representamos auditoria do Oracle.

## Componentes
- `mana.js`: desenho geométrico próprio, tokens genéricos, híbridos, virada e desvirada, neve, energia, Phyrexia; uso no texto e no cabeçalho.
- `engine.js`: renderizador, catálogo, edição individual, medidas e guias, preflight, persistência local, exportação/importação de ajustes.
- `style.css`: temas, cores, tipos, molduras próprias, classic/basic/showcase/premium/signature/exibição, A4.
- `decks/<deck>/cards.js`: dados migrados. `art-*.js`: ativos rasterizados separados, carregados localmente, sem requisição API.
- Ajustes exportados em JSON são diffs por índice e versão, não modificam o Git automaticamente. Para versionar, enviar JSON e fazer commit revisado; IDs permanecem estáveis dentro de cada edição. Não importar ajustes de outro deck.

## Validação
Relatório de composição verifica campos, presença de arte, repetição exata, símbolos inválidos e overflow. Avisos de resolução não implicam perda obrigatória de qualidade, dependem da área de impressão; 744×1039 px é a referência aproximada para toda a carta a 300 DPI. O preflight não valida regras oficiais, recorte subjetivo nem fidelidade cromática da gráfica. Conferir manualmente antes de impressão. Layout: A4 210×297, 3×3, corte 63×88, sangria 2mm, raio 3mm. Imprimir com escala 100% e gráficos de fundo.
Layouts especializados de saga, aventura, planeswalker, split e dupla face ainda exigem componentes dedicados se entrarem em uma futura edição; não fingimos suporte integral ao renderizador dessas mecânicas.

## Referências de arquitetura e atribuição
- PipGlyph (https://www.pipglyph.com/) — referência conceitual de edição e pips; não reutilizamos código ou ativos.
- frnsys/mtg_custom_cards (https://github.com/frnsys/mtg_custom_cards) — referência de preparação em lote; não importamos código sem licença.
- Magic Card Designer (https://www.figma.com/community/file/773439497184575668) — referência de variantes.
- Artefaccto, MTG Traduções Brasil (https://www.figma.com/community/file/1499918540092998315) — referência de componentização PT-BR.
Nenhuma moldura, selo, fonte ou símbolo oficial foi copiado dos templates. Cartas de teste não oficiais para uso pessoal casual, fora de eventos sancionados. Consulte política Wizards: https://magic.wizards.com/en/news/announcements/proxies-policy-and-communication-2016-01-14.

## Histórico
1.0 — motor comum, migração dos quatro conjuntos, edição local, preflight, HTML-first. Provas H1 e PDFs anteriores intactos.

## Engine 1.1 — sistema visual editorial

Referências de linguagem: PipGlyph (editor, pips, ajuste de texto, tipos de carta); os dois modelos comunitários Figma indicados pelo usuário (hierarquia, campos e variantes). Não incorpora os arquivos, código, fontes ou molduras proprietários desses projetos. A implementação utiliza geometrias originais em CSS e SVG, fontes serifadas do sistema e as ilustrações existentes.

- Componentes: título/custo, arte, faixa de tipo, regras e rodapé/poder. Medidas em mm, caixas independentes, contraste e tipografia hierarquizada. Múltiplas opções em linhas separadas.
- Cor de mana determina a paleta; artefatos incolores têm base metálica neutra; terrenos não têm custo no título; básicos usam símbolo de produção em destaque. Multicolor usa tonalidades das cores presentes.
- Acabamentos independentes: clássico, showcase, premium iridescente (simulação digital), assinatura do comandante e básico. Raridade só quando registrada na fonte, sem atribuir raridades oficiais não confirmadas.
- Reuso integral das listas e ilustrações; edição individual, conferência, A4 63 × 88 mm e sangria 2 mm preservadas. Artes horizontais em destaque são contidas para reduzir recorte; não são novas artes verticais.
- Fontes e símbolos não dependem de serviços externos. Conferência visual no navegador e prova física continuam obrigatórias antes da impressão.
