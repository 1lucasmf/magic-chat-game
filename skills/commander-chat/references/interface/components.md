# Componentes e convenções
- Cabeçalho: Partida ID · rev n · Turno n · fase · ativo · prioridade. Indicadores de fases e passagem somente quando legal.
- Vida ❤️, biblioteca 📚, mão ✋, cemitério 💀, exílio, dano de comandante por origem. Mana: ⚪ W, 🔵 U, ⚫ B, 🔴 R, 🟢 G, ◇ C; números em círculo para genérico. Não confundir genérico com incolor.
- Fontes: nomes/IDs, livre/virada, opções de cor (um terreno dual não fornece duas manas automaticamente), quantidade produzida, restrições. Separar mana flutuante, potencial de fontes, tesouros e custos em vida. Exibir total de potencial apenas se derivado de opções compatíveis; marcar “até N” quando dependente de escolhas.
- Carta: ID estável por instância (ex. P1-C07), nome, custo, miniatura verificada da carta/edição ou proxy confirmado, tipo, P/T atual, status, efeito relevante. Para permanentes iguais e fichas equivalentes, agrupar só quando estados idênticos; preservar IDs individuais.
- Mão interativa: seleção local não joga a carta. Detalhes exibidos ao selecionar; botão solicita ação de conjurar/com custo, alvo e modo específicos quando necessários. No celular, linhas/cards compactos. Nunca exigir números de carta sem mostrar nomes.
- Pilha: topo primeiro, origem, controlador, alvos, modos, prioridade, gatilhos a colocar, quem deve escolher; resolução somente após passes de todos.
- Controles contextuais: Baixar terreno, Conjurar, Ativar habilidade, Reconhecer gatilho, Pagar/Não pagar, Passar prioridade, Ir ao combate, Confirmar atacantes, Confirmar bloqueios, Encerrar turno, Ver mesa completa, Consultar carta, Análise tática, Salvar/Retomar quando disponível.
- Cada botão funcional envia uma ação textual inequívoca com partida e revisão atuais, IDs selecionados e intenção; ação desatualizada é rejeitada pelo árbitro. Não enviar ações só porque seleção mudou. Opções ilegais não podem ser apresentadas como executáveis.
- Texto equivalente aceito (ex.: “baixo Montanha”, “ativo Magda sacrificando cinco Tesouros”, “ataco com C1 e C2”). Ambiguidade → pergunta curta; não escolher alvos, mana ou pagamentos relevantes.
- Sem componentes interativos: oferecer comandos em Markdown, nunca botões falsos. A interface deve ser recriada por resposta a partir do estado, não ser tratada como banco de dados.

Mesa mobile: consulta é sempre neutra e somente leitura; ação posterior é distinta, com custo/alvos/modos validados. O controle de modo e a inspeção não incrementam revisão. Dicas sob demanda no mobile; não escolher carta automaticamente. Consulte mobile.md.
