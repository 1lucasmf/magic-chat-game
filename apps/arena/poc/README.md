# Arena Web — prova de conceito 0.6.0-poc

Teste visual e de integração, com três cartas e cenário originais. Não é um motor Commander nem uma partida real; nenhum deck, arte oficial, lista ou estado privado foi copiado. A Arena 0.5.2 permanece canônica para jogar no ChatGPT.

## Demo visual
Abra `index.html` no navegador (arquivo único, ilustrações originais incorporadas). Sem assinatura, servidor ou IA. Escolha uma carta, leia o efeito, confirme e veja uma reação local. Converse com o guia de demonstração. O objetivo é avaliar miniaturas, hierarquia, autonomia e chat no celular.

## Copilot de verdade
O pacote antigo @github/copilot-sdk foi descontinuado; a dependência fixada é o sucessor oficial @microsoft/copilot-sdk 2.0.16, que continua suportando autenticação GitHub. [Migração](https://github.com/microsoft/copilot-sdk/blob/main/docs/v2-breaking-changes.md).

No seu computador, obtenha o repositório e use Node.js 22+:
```sh
cd apps/arena/poc
npm ci
npm test
```
Autentique o Copilot na sua própria conta pelo cliente/CLI oficial. Se necessário, use o fluxo de login interativo do Copilot CLI; não coloque token neste HTML, GitHub ou chat. [Autenticação oficial](https://docs.github.com/en/copilot/how-tos/copilot-sdk/auth/authenticate).

PowerShell (Windows):
```powershell
$env:ARENA_COPILOT = "1"
npm start
```
Linux/macOS:
```sh
ARENA_COPILOT=1 npm start
```
Abra http://127.0.0.1:8787 e pressione **Testar GitHub Copilot**. Só muda para modo Copilot se retornar uma resposta real JSON válida. Falha não aplica ação. É uma chamada real por teste/pergunta/jogada; até 30 chamadas por execução do servidor (não é um teto de custo), sem chamadas automáticas. Revise créditos do Copilot antes de iniciar. A latência mostrada inclui inicialização e inferência.

## Teste no celular pela mesma rede Wi-Fi
Primeiro valide no computador. Na rede doméstica confiável, configure `ARENA_BIND=0.0.0.0` e um `ARENA_ACCESS_CODE` longo e aleatório (mínimo 12 caracteres) no processo do servidor, além do opt-in acima. Abra `http://IP-LOCAL-DO-PC:8787` no celular. A primeira tentativa de conexão pedirá o código; repita o teste depois de fornecê-lo. O código é só da Arena, não é sua credencial GitHub; o HTTP local não oferece criptografia, não encaminhe porta para internet. Para publicação online real, será necessário TLS, autenticação robusta e backend privado. GitHub Pages serve apenas o modo demo.

## Contrato
O navegador mantém o estado efêmero e envia apenas contexto do cenário inventado. O servidor usa SDK em modo empty, sem ferramentas disponíveis, sem descoberta de configuração, com memória desativada e diretório temporário, tenta apagar a sessão e remover o diretório ao terminar cada solicitação. A resposta do Copilot é texto + uma reação opcional de uma lista fechada; efeitos são calculados na interface. Histórico recente fornece contexto; não é sessão persistente real nem validação de regras de Magic. Uma resposta malformada ou erro não altera estado. Non-production: um único usuário local e sem persistência, sem streaming, sem isolamento multiusuário.

## Critérios de aceite
- Abrir em Android e desktop; três cartas legíveis e consultáveis.
- Selecionar sem jogar; confirmar explicitamente; chat e estado acompanham a ação.
- Resposta real do SDK e tempo exibido; falhas explícitas, sem substituição por simulação.
- Confirmar consumo, qualidade e latência em pelo menos três ações + duas perguntas.
- Só então decidir evolução do módulo Arena e reuso do catálogo e protocolo existente.

## Estado verificado
SDK 2.0.16 instalado e runtime iniciado. O endpoint detectou falta de autenticação no ambiente de teste; inferência real permanece pendente de login do proprietário. Testes automatizados verificam contrato, estado, respostas inválidas e modo opt-in.

## Arena Web 0.7 — Confronto de Rotas
Acesse **Arena Web · Duelo contra IA** pelo menu da home ou abra `duel.html` diretamente. O protótipo 0.6 em `index.html` foi mantido. O 0.7 é um jogo original completo de duelo tático, não um motor Commander nem uma reprodução de Magic: 13 tipos de cartas com ilustrações próprias (quatro reaproveitadas e nove novas), dois baralhos de 22 cartas, mão inicial de 5, 24 de vitalidade, três rotas por lado, foco e ações por rodada, combate simultâneo por rota, cura, proteção, dano persistente, cemitério, desgaste e resultado final. As regras exatas estão na janela Regras.

**IA local:** modos Expert e Normal funcionam em arquivo HTML independente e no GitHub Pages, sem servidor, assinatura ou créditos. Usam somente mão própria e mesa pública, com avaliação tática de ações legais. Não são modelos de linguagem. O campo, a mão, recursos e cemitério ficam visíveis simultaneamente em desktop/tablet. A partida pode ser guardada e retomada no armazenamento do navegador; não há sincronização entre dispositivos.

**Copilot SDK:** rode `npm ci` e habilite `ARENA_COPILOT=1` conforme acima; abra http://127.0.0.1:8787/duel.html e escolha Copilot no lobby. A cada ação do adversário, `/api/duel` recebe somente visão pública, mão própria do adversário e opções legais, o SDK retorna um ID e o motor valida novamente antes de aplicar. Não há fallback silencioso: falhas pausam o adversário, permitindo repetir ou trocar expressamente para IA local. O limite padrão de 30 chamadas por execução é experimental, não teto de custo; `ARENA_MAX_CALLS` permite configurar entre 1 e 120 conscientemente. Para LAN, siga as condições de segurança e código de acesso acima. Não usar em servidor público. A resposta real do SDK ainda depende da autenticação do proprietário. O diário/guia local são determinísticos; não há chat LLM geral na versão 0.7.

**Fontes e testes:** `duel-engine.cjs` contém regras e IA, `duel-adapter.cjs` contrato do modelo, `duel-template.html`, `duel-style.css`, `duel-ui.js`, `duel-art.css` são fontes da interface. `node build-duel.cjs` gera HTML autônomo com as artes; `node --test duel-test.cjs` valida motor, 100 partidas completas entre bots, integridade, ocultação de mãos, adapter, HTML e servidor; `npm test` preserva o teste histórico. Não duplicar as regras no SDK nem versionar estados privados.

## Seleção dos decks salvos — Arena 0.7.1
[Selecionar decks Commander](commander-lobby.html) é um lobby separado que usa metadados gerados do catálogo e coleção reais. A escolha é independente, por família e versão explícita, com status, links TXT/manifests, espelhos e proposta JSON de lobby 0.5.1. Copie e cole a configuração no projeto Magic/Commander Chat para revisão antes de começar. O navegador não executa regras de Magic; o motor original Confronto de Rotas continua separado. `python tools/build_core.py` regenera o HTML a partir de `decks/lobby-index.json` (gerado do catálogo) e `core/collection.json`; não editar a projeção manualmente.
