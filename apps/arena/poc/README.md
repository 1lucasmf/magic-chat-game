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
