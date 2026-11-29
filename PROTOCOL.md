# PROTOCOL.md — Protocolo experimental (Fase I)

> Documento operacional. Baseado no plano de pesquisa §2, §3, §5, §6, §7, §8.

## 1. Definições formais

Ver `docs/definicoes_operacionais.md`. Resumo:

- **Ambiente:** \(E_{0:T}=(e_0,\ldots,e_T)\) com variáveis mensuráveis (glicose, O₂, temperatura, pH, etc.).
- **Busca:** processo físico de amostragem de candidatos; conjunto \(\mathcal{S}_{G,E}\); trajetória \(\pi\); custo \(C_B(\pi)=(T_B,ATP_B,N_B,D_B,\varepsilon_B)\).
- **Decisão:** transição estável \(d:(G,E,B,H)\to a\).
- **Verificação:** \(V(s\mid G,E,B)\in[0,1]\).
- **Busca completa:** avaliação exaustiva de \(\mathcal{S}_{G,E}\).
- **Modificação do problema:** \(P=(\mathcal{S},V,U,\varepsilon,T_{\max})\), \(\mathcal{M}_{G,B,H,E}(P)=P'\).

## 2. Sistema experimental (Fase I)

**Modelo:** toggle switch de 2 genes (Gardner et al. 2000), acoplado a orçamento energético \(B\).

Implementação: `src/grn/toggle_switch.py`, `src/grn/simulation.py`.

Dinâmica:
\[
\frac{dx}{dt} = \frac{\alpha_x(B)}{1+y^\beta} - \gamma x + \sigma(B)\xi_x,\quad
\frac{dy}{dt} = \frac{\alpha_y(B)}{1+x^\beta} - \gamma y + \sigma(B)\xi_y
\]
com \(\alpha_i(B)=\alpha_{0,i}B\), \(\sigma(B)=\sigma_0(1-B+\varepsilon)\).

Estados fenotípicos: A (x alto, y baixo), B (x baixo, y alto).

## 3. Condições experimentais

- **Níveis energéticos:** \(B\in\{1.00,0.75,0.50,0.30,0.15\}\).
- **Genótipos:** symmetric (\(\alpha_{0,x}=\alpha_{0,y}=5\)), asymmetric (\(\alpha_{0,x}=5,\alpha_{0,y}=3\)).
- **Taxas de mudança ambiental:** slow (0.001), medium (0.01), fast (0.05).
- **Trajetórias:** \(n\ge 1000\) por condição (piloto: 5–10).
- **Sementes:** 30 independentes (piloto: 10).
- **Duração:** \(\ge 100\times\) constante de relaxação (piloto: 300–2000 passos, dt=0.1).
- **Ablação:** rede sem adaptação das conexões.

## 4. Comparadores (7)

1. **Rede fixa** (`fixed`): parâmetros constantes, \(\alpha\) não escala com \(B\).
2. **Rede adaptativa OTRA** (`otra`): \(\alpha\) escala com \(B\), ruído aumenta com \(1-B\).
3. **Rede adaptativa sem memória** (`no_memory`): adaptação sem histerese.
4. **Rede com limiar MUTARIC** (`mutaric_threshold`): limiar \(\theta(B)=\theta_0+\alpha(1-B)\).
5. **Busca exaustiva** (`exhaustive`): enumeração de grid, convergência para ótimo de custo.
6. **Aleatória** (`random`): decisão aleatória.
7. **Ótima** (`optimal`): programação dinâmica (aproximada via grid fino).

Implementação: `src/grn/comparators.py`.

## 5. Métricas (Fase I)

Primárias:
- **Número de estados visitados** (espaço acessível).
- **Número de atratores** (estados fenotípicos distintos).
- **Limiar de decisão** (θ).
- **Informação mútua** \(I(E;A)\) (a implementar).
- **Custo energético** total.
- **Distância da solução ótima** (regret).

Secundárias (§5): IREA, ABV, DP, IEE, Regret, \(R^*\).

## 6. Análise estatística

- Mínimo 3 réplicas biológicas (computacionais: 30 sementes).
- Réplicas técnicas não contam como independentes.
- Modelo misto: lote como efeito aleatório; fatores fixos: genótipo, energia, ambiente, tempo.
- Interação principal: genótipo × energia × ambiente.
- Controle de múltiplos testes: Benjamini–Hochberg.
- Apresentação: tamanho de efeito + IC 95%.

Modelo:
\[
Y = \beta_0 + \beta_G G + \beta_B B + \beta_E E + \beta_{GB}GB + \beta_{BE}BE + \beta_{GE}GE + \beta_{GBE}GBE + u_{\text{lote}} + \epsilon.
\]

## 7. Critério de confirmação (§7.3)

A hipótese H1 será sustentada apenas se:
1. Baixa energia alterar ≥2 componentes de \(P\).
2. A alteração superar simples desaceleração temporal.
3. A manipulação genética modificar a transformação.
4. O efeito se repetir fora da distribuição de treinamento.
5. O resultado resistir a controles de dano celular geral.
6. Houver relação dose-resposta.
7. A política modificada produzir vantagem de viabilidade ou economia de energia.

## 8. Controles críticos (§8)

1. **Lentidão vs reformulação:** equalizar nº de eventos, não tempo cronológico.
2. **Dano inespecífico:** medir viabilidade, ROS, apoptose, recuperação.
3. **Custo oculto:** síntese, degradação, memória, crescimento, reprodução.
4. **Espaço de busca definido pelo pesquisador:** usar ≥3 definições (estados de expressão, fluxos metabólicos, ações fenotípicas).
5. **Parâmetros pós-hoc:** congelar antes do teste final; conjunto de validação intocado.
6. **Comparação com modelos simples:** regressão logística, modelo linear, rede fixa, aleatório, "sempre conservador", "sempre exploratório".

## 9. Falsificação

- H0: redução de energia apenas desacelera (\(P'=P, T'>T\)).
- H1: redução de energia modifica o problema efetivo (\(P'\neq P\)).
- Se modelo simples explicar o mesmo resultado, rejeitar interpretação complexa.

## 10. Execução

Script: `experiments/E01_energy_levels/run_toggle.py`.
Resultados: `results/E01_toggle_switch.json`.
Testes: `tests/test_toggle_switch.py`.
