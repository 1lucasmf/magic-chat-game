# Estudo de viabilidade — Commander Chat + ChatGPT Sites
Data: 2026-12-23. Investigação somente; nenhum site/plugin criado ou implantado nesta etapa.

## Capacidades verificadas documentalmente
- ChatGPT Sites no Plus permite publicar sites privados, UI responsiva própria, armazenamento e ferramentas. A documentação vigente informa hospedagem sem cobrança adicional até 31/01/2027, com limites de uso e armazenamento; condições posteriores ainda não conhecidas. https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites
- Um Site pode publicar servidor MCP e criar plugin privado correspondente. https://help.openai.com/en/articles/20001547-hosting-a-plugin-with-chatgpt-sites
- A especificação de UI para plugins prevê componentes dentro de ChatGPT, modos tela cheia e chamadas a ferramentas/mensagens de seguimento pela ponte da UI. https://developers.openai.com/plugins/build/chatgpt-ui
- Plugins e interfaces variam por dispositivo e permissões. https://help.openai.com/en/articles/20001256-plugins-in-chatgpt

## Hipótese de menor custo
Site privado como tabuleiro e armazenamento de estado, plugin MCP com ferramentas de leitura/validação/submissão de intenção. ChatGPT segue adversário/árbitro/coach. Não depender de API paga inicialmente. O Site sozinho não inicia automaticamente uma nova mensagem em uma conversa ChatGPT existente; a ponte de UI de plugin dentro do ChatGPT é uma via documentada, ainda não verificada em Site-hosted plugin + Android. Não assumir integração garantida.

## Protótipo futuro, somente com autorização
- Usar a biblioteca de decks, o public-state e a projeção mobile atual. Estado privado no armazenamento autenticado; fornecer ao navegador apenas a projeção autorizada (nunca mão adversária ou grimório).
- Uma mesa de demonstração explicitamente rotulada, sem estatística real. Mostrar mão de 7, miniatura original e ampliação, texto PT, seleção local, ação separada. Comandos de validação recebem match_id/revision/card_id; idempotência e bloqueio de revisão obsoleta.
- Testar: tocar inspeciona sem alterar estado, jogador formula e confirma uma ação, ferramenta valida, IA joga quando solicitada, UI atualiza, recarregamento retoma estado, Android Chrome/app ChatGPT e tablet, sem alternância excessiva de telas. Conferir se a UI plugin consegue enviar mensagem de seguimento no cliente móvel e se está disponível na configuração pessoal.
- Se integração falhar, manter mesa mobile no chat e escolher conscientemente entre usar site como painel com turno via chat ou cliente integrado. Não tentar automatizar sessão web privada nem colocar tokens no JavaScript. Não publicar dados privados.
- Avaliar custo futuro de hosting, latência, volume de uso de GPT e manutenção antes de mover partidas reais. Não prometer motor completo de Magic nem automatizar gatilhos/decisões do usuário.
