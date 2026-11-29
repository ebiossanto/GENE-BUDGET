# PROTOCOL.md — Protocolo experimental (rascunho)

> Este documento será preenchido conforme o plano de pesquisa (§7). Status: rascunho.

## 1. Definições formais

Ver `docs/definicoes_operacionais.md`. Resumo:

- Ambiente: sequência temporal \(E_{0:T} = (e_0,\ldots,e_T)\).
- Busca: processo físico de amostragem de candidatos; conjunto \(\mathcal{S}_{G,E}\).
- Decisão: transição estável \(d:(G,E,B,H)\to a\).
- Verificação: \(V(s\mid G,E,B)\in[0,1]\).
- Busca completa: avaliação exaustiva de \(\mathcal{S}_{G,E}\).
- Modificação do problema: \(P=(\mathcal{S},V,U,\varepsilon,T_{\max})\), transformação \(\mathcal{M}_{G,B,H,E}(P)=P'\).

## 2. Condições experimentais

A definir: níveis energéticos \(B\in\{1.00,0.75,0.50,0.30,0.15\}\), genótipos, ambientes.

## 3. Medidas

A definir: IREA, ABV, DP, IEE, Regret, \(R^*\).

## 4. Análise estatística

Modelo misto, Benjamini–Hochberg, tamanho de efeito + IC 95%.

## 5. Critério de confirmação (§7.3)

A hipótese principal será sustentada apenas se todos os 7 critérios forem atendidos.
