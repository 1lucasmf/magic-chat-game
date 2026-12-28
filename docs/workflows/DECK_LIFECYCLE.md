# Ciclo de vida de deck
1. **Deck Lab:** localizar contexto em core/collection.json; importar lista real e validar estrutura. Comparar com todas as versões por assinatura; se igual, reutilizar a referência.
2. **Core:** criar versão apenas se composição/comandantes mudaram; guardar fonte e status; resolver Oracle/aliases e legalidade vigente. Não pressupor que a lista física ou o Bracket estejam confirmados.
3. **Deck Guides:** reaproveitar fatos de carta, atualizar estratégia específica somente quando muda. Registrar cartas-chave recomendadas que não estão na lista.
4. **Arena:** carregar versão explícita; verificar legalidade atual antes de iniciar; sem improvisar estado. Experimentar a versão candidata e registrar feedback privado.
5. **Deck Lab:** decidir se o candidato deve virar referência online ou física, com confirmação do usuário. Mudar ponteiro, não lista histórica.
6. **Card Studio:** identificar mudanças de composição vs edição de impressão existente; preparar apenas peças necessárias, fichas e exibições separadas das 100. Não inferir correspondência entre prova e lista.
7. **Performance:** guardar resultados e observações privados; distinguir partida física e simulada.
8. Atualizar catálogo, core/collection.json, histórico e documentação; regenerar com python tools/build_core.py e rodar testes.
