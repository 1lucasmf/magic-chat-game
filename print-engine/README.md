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

## Engine 1.2 — composição rígida para impressão
- Grade fixa dos campos em todas as cartas jogáveis (título 9,2 mm; arte 35 mm; tipo 5,2 mm; regras no espaço restante; rodapé 5,1 mm). Nenhum bloco muda de tamanho pelo conteúdo, inclusive em catálogo e modal.
- Ilustração inteira com contain, sem distorção nem corte adicional. A diferença de proporção é preenchida por extensão suave da própria arte. Imagens que já vieram recortadas não são reconstruídas; não se promete recuperar informação inexistente.
- Variante Arte inteira para ilustrações de retrato, com campos flutuantes nas mesmas posições; escolha editorial, não raridade oficial.
- Ajuste tipográfico em passos de 0,15 pt, até 6,0 pt para regras longas; tamanhos inferiores a 6,8 pt geram aviso na conferência. Se o conteúdo ainda não couber, bloquear a impressão em vez de cortar ou alterar regras.
- Palavras-chave e modificadores de poder/resistência destacados em negrito, sem reescrever o texto e sem modificar símbolos de mana. A cor e a raridade continuam independentes.
- Mantém dados, artes, 63 × 88 mm, sangria 2 mm, nove por A4 e histórico Git. Sem PDF nesta fase.

O acabamento Arte inteira é reservado à proporção de retrato; artes horizontais exibem automaticamente o Showcase, evitando que as caixas encubram o assunto principal.

## Engine 1.3 — arte de ponta a ponta

- Retoma a grade e a tipografia 1.2 sem alterar as listas ou os arquivos de arte originais. A janela de arte é preenchida em A4, catálogo e edição individual, preservando a proporção e todos os pixels da imagem de origem na região central.
- O compositor local usa extensão refletida da textura periférica (sem fundo duplicado desfocado). Imagens que exigem mais de 16% de complemento são sinalizadas na Conferência para revisão artística; isso não equivale a reconstrução de detalhes perdidos no PDF. Sem distorção deliberada do tema central.
- Quatro artes recuperadas da sessão de recomposição por IA: Cloud 20 (comandante), Cloud 19 (Floresta), Terra 20 (Montanha), Thorin 11 (Sinete Boros). Os ativos alternativos estão em `art-recomposed/`; são independentes e reversíveis, e as fontes anteriores permanecem no Git. As proporções são próximas à janela 760 × 462, e os ativos foram codificados para WebP de 1024 px de largura.
- A opção Arte inteira continua limitada a retratos; exibições usam sua própria área completa. O zoom da arte não recorta mais a imagem; os controles de enquadramento posicionam a fonte na extensão.
- A impressão pelo botão da oficina espera todas as composições e sinaliza artes ilegíveis. Os avisos de grande extensão ainda exigem inspeção humana (39 cartas calculadas com a geometria do conjunto original após substituição das quatro artes); não houve outpainting IA individual das 217 peças.
- Testes: `node art-fit.test.cjs` (geometria) e `node validate.cjs` (dados, símbolos e integridade dos ativos de recomposição). A prova visual do navegador e a impressão física continuam necessárias.


HTMLPreview: a versão 1.3 resolve o deck a partir do URL aninhado e carrega os arquivos de dados como JSON validado, evitando falhas de MIME ao anexar scripts dinâmicos do GitHub. O caminho local continua funcionando sem rede.

## Engine 1.3.1 — peças de exibição sem moldura
- As peças de exibição (Thorin 65, Terra 24 e Radagast 101) agora mostram somente a ilustração até as bordas, sem títulos, legendas, molduras ou sombras sobre a imagem. O nome permanece no modal e na identificação acessível.
- Terra e Thorin tiveram suas molduras e textos incorporados removidos com retoque por IA; os arquivos-fonte anteriores seguem intactos. Radagast reutiliza a arte limpa já existente.
- As cartas jogáveis e seus layouts, as guias de corte e a grade A4 não sofreram alterações.
