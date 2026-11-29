# PRÉ-REGISTRO OSF — GENE-BUDGET (Fase I)

> Versão final para submissão ao Open Science Framework.
> Projeto: https://github.com/ebiossanto/GENE-BUDGET

## Título
GENE-BUDGET: Modificação Genético-Bioenergética de Problemas Computacionais em Sistemas Vivos sob Insuficiência Energética

## Autores
Euzébio Soares dos Santos (ebiossanto)

## Data de submissão
2026-11-29 (a confirmar)

## Hipótese primária
**H1:** A redução do orçamento energético \(B\) modifica o problema computacional efetivo enfrentado pelo sistema vivo, e não apenas desacelera sua execução.

Formalmente: \(\mathcal{M}_{G,B,H,E}(P)=P'\neq P\) quando \(B<B_{\text{alto}}\).

## Métrica primária
**IREA** (Índice de Redução do Espaço Acessível):
\[
IREA = 1 - \frac{|\mathcal{S}_{\text{acessível}}(B)|}{|\mathcal{S}_{\text{acessível}}(B_{\text{alto}})|}.
\]

**Operacionalização exata:**
- \(B_{\text{alto}} = 1.00\) (regime abundante).
- \(|\mathcal{S}_{\text{acessível}}(B)|\) = número de células ocupadas numa grade \(K \times K\) (K=20) sobre o espaço de fases \([0, 10]^2\), contando células visitadas por pelo menos uma trajetória.
- Esperado: \(IREA>0\) e crescente com \(1-B\).

## Métricas secundárias
Número de atratores, limiar \(\theta(B)\), custo energético total, regret, informação mútua \(I(E;A)\).

## Design experimental
- **Sistema:** toggle switch de 2 genes (Gardner et al. 2000), acoplado a \(B\).
- **Níveis de energia:** \(B\in\{1.00,0.75,0.50,0.30,0.15\}\).
- **Genótipos:** symmetric (\(\alpha_{0,x}=\alpha_{0,y}=5.0\)), asymmetric (\(\alpha_{0,x}=5.0,\alpha_{0,y}=3.0\)).
- **Ambientes:** slow (taxa 0.001), medium (0.01), fast (0.05).
- **Comparadores:** 7 (fixed, otra, no_memory, mutaric_threshold, exhaustive, random, optimal).
- **Trajetórias:** \(n\ge 1000\) por condição.
- **Sementes:** 30 independentes (lista abaixo).

## Exclusões
- Trajetórias com valores NaN ou Inf.
- Trajetórias onde \(|x_i(t)| > 10^6\) ou \(|y_i(t)| > 10^6\) (divergência numérica).
- Trajetórias onde o integrador (Euler-Maruyama, dt=0.1) falha (exceção).
- Sementes com erro de integração.

## Parâmetros congelados (valores literais)

| Parâmetro | Valor |
|---|---|
| \(\alpha_{0,x}\) (symmetric) | 5.0 |
| \(\alpha_{0,y}\) (symmetric) | 5.0 |
| \(\alpha_{0,x}\) (asymmetric) | 5.0 |
| \(\alpha_{0,y}\) (asymmetric) | 3.0 |
| \(\beta\) (Hill) | 2.0 |
| \(\gamma\) | 1.0 |
| \(\sigma_0\) | 0.3 |
| \(\varepsilon\) (piso de ruído) | 0.05 |
| \(\theta_0\) | 2.5 |
| \(\alpha\) (MUTARIC) | 2.0 |
| dt | 0.1 |
| n_steps (piloto) | 300–500 |
| n_steps (final) | 2000 |
| grid (exaustiva) | 20–40 |
| K (grade IREA) | 20 |
| \(x_{\max}\) | 10.0 |
| env_rate (slow) | 0.001 |
| env_rate (medium) | 0.01 |
| env_rate (fast) | 0.05 |

Congelados antes do teste final. Qualquer alteração exige novo pré-registro.

## Sementes computacionais (30, lista completa)

Gerador: `numpy.random.default_rng(seed)`.

```
42, 123, 456, 789, 1011, 1337, 2024, 2718, 3141, 4242,
5000, 5555, 6000, 6500, 7000, 7500, 8000, 8500, 9000, 9500,
10000, 10500, 11000, 11500, 12000, 12500, 13000, 13500, 14000, 14500
```

Sementes de validação (6): 12000, 12500, 13000, 13500, 14000, 14500.
Sementes de exploração (24): as restantes.

Arquivo: `data/metadata/seeds.json`.

## Análise estatística
- Modelo misto com lote como efeito aleatório.
- Fatores fixos: genótipo, energia, ambiente, tempo.
- Interação: genótipo × energia × ambiente.
- Benjamini–Hochberg (FDR).
- Tamanho de efeito (Cohen's d) + IC 95%.

## Critérios de sucesso
**Regra lógica:** H1 aceita se e somente se:
1. Critério primário: \(IREA > 0\) com \(p_{\text{FDR}} < 0.05\) e Cohen's \(d > 0.5\).
2. Pelo menos 5 dos 7 critérios secundários satisfeitos:
   a. Baixa energia altera ≥2 componentes de \(P\).
   b. A alteração supera simples desaceleração temporal.
   c. A manipulação genética modifica a transformação.
   d. O efeito se repete fora da distribuição de treinamento.
   e. O resultado resiste a controles de dano celular geral.
   f. Houver relação dose-resposta.
   g. A política modificada produz vantagem de viabilidade ou economia de energia.

Se o critério primário não for satisfeito, H1 é rejeitada.

## Reprodutibilidade
- Código: https://github.com/ebiossanto/GENE-BUDGET
- Dependências: `requirements.txt`, `pyproject.toml`.
- CI: GitHub Actions.
- Dados: `data/raw/` (sob demanda), `results/`.
- Provas formais: `lean_project/` (Lean 4).
- Verificação SMT: `src/formal_verification/` (Z3).
