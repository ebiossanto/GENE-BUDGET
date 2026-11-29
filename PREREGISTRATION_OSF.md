# PRÉ-REGISTRO OSF — GENE-BUDGET (Fase I)

> Versão final para submissão ao Open Science Framework.
> Projeto: https://github.com/ebiossanto/GENE-BUDGET

## Título
GENE-BUDGET: Modificação Genético-Bioenergética de Problemas Computacionais em Sistemas Vivos sob Insuficiência Energética

## Autores
Euzebio (ebiossanto)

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
Esperado: \(IREA>0\) e crescente com \(1-B\).

## Métricas secundárias
Número de atratores, limiar \(\theta(B)\), custo energético total, regret, informação mútua \(I(E;A)\).

## Design experimental
- **Sistema:** toggle switch de 2 genes (Gardner et al. 2000), acoplado a \(B\).
- **Níveis de energia:** \(B\in\{1.00,0.75,0.50,0.30,0.15\}\).
- **Genótipos:** symmetric, asymmetric.
- **Ambientes:** slow, medium, fast.
- **Comparadores:** 7 (fixed, otra, no_memory, mutaric_threshold, exhaustive, random, optimal).
- **Trajetórias:** \(n\ge 1000\) por condição.
- **Sementes:** 30 independentes.

## Exclusões
- Trajetórias com NaN/Inf.
- Trajetórias com divergência numérica.
- Sementes com erro de integração.

## Parâmetros congelados
Ver `PREREGISTRATION.md` seção 5. Congelados antes do teste final.

## Análise estatística
- Modelo misto com lote como efeito aleatório.
- Fatores fixos: genótipo, energia, ambiente, tempo.
- Interação: genótipo × energia × ambiente.
- Benjamini–Hochberg (FDR).
- Tamanho de efeito (Cohen's d) + IC 95%.

## Critérios de sucesso
7 critérios (§7.3 do plano): ≥2 componentes de \(P\) alterados, superar desaceleração, manipulação genética modifica transformação, efeito fora da distribuição, resistir a controles, dose-resposta, vantagem de viabilidade/economia.

## Sementes computacionais
Base: 42, 123, 456, ... (30 sementes). Gerador: `numpy.random.default_rng(seed)`.

## Reprodutibilidade
- Código: https://github.com/ebiossanto/GENE-BUDGET
- Dependências: `requirements.txt`, `pyproject.toml`.
- CI: GitHub Actions.
- Dados: `data/raw/` (sob demanda), `results/`.
