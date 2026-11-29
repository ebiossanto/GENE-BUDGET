# Definições operacionais

Resumo das definições formais do plano de pesquisa (§2).

## Ambiente
\(E_{0:T} = (e_0,\ldots,e_T)\), com variáveis mensuráveis (glicose, nitrogênio, O₂, temperatura, pH, osmolaridade, toxina, sinais, recursos espaciais).

## Busca biológica
Processo físico pelo qual o sistema gera/amostra mais de um estado candidato antes de estabilizar uma resposta.
\(\mathcal{S}_{G,E} = \{s_1,\ldots,s_n\}\) alternativas permitidas.
Trajetória \(\pi=(s_{t_0},\ldots,s_{t_f})\).
Custo \(C_B(\pi) = (T_B, ATP_B, N_B, D_B, \varepsilon_B)\).

## Decisão
Transição estável \(d:(G,E,B,H)\to a\). Alternativas distintas, mecanismo seletivo, resultado observável, persistência mínima.

## Verificação
\(V(s\mid G,E,B)\in[0,1]\) probabilidade de aceitação (balanço estequiométrico, ATP/ADP, crescimento, marcador, sobrevivência, erro homeostático).

## Busca completa
Avaliação exaustiva de \(\mathcal{S}_{G,E}\): \(C_{\text{exaustiva}}\propto |\mathcal{S}_{G,E}|\).

## Modificação do problema
\(P=(\mathcal{S},V,U,\varepsilon,T_{\max})\), transformação \(\mathcal{M}_{G,B,H,E}(P)=P'=(\mathcal{S}',V',U',\varepsilon',T'_{\max})\). Núcleo formal da pesquisa.
