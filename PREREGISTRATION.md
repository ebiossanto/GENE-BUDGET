# PREREGISTRATION.md — Pré-registro (Fase I)

> A ser submetido ao Open Science Framework (OSF) antes da análise final.
> Autor: Euzébio Soares dos Santos (ebiossanto).

## 1. Hipótese primária

**H1:** A redução do orçamento energético \(B\) modifica o problema computacional efetivo enfrentado pelo sistema vivo, e não apenas desacelera sua execução.

Formalmente: \(\mathcal{M}_{G,B,H,E}(P)=P'\neq P\) quando \(B<B_{\text{alto}}\), por combinação de poda, limiar, compressão, memória, aproximação e abandono.

## 2. Métrica primária

**IREA (Índice de Redução do Espaço Acessível):**
\[
IREA = 1 - \frac{|\mathcal{S}_{\text{acessível}}(B)|}{|\mathcal{S}_{\text{acessível}}(B_{\text{alto}})|}.
\]

**Operacionalização exata:**
- \(B_{\text{alto}} = 1.00\) (regime abundante).
- \(|\mathcal{S}_{\text{acessível}}(B)|\) = número de células ocupadas numa grade \(K \times K\) (K=20) sobre o espaço de fases \([0, x_{\max}]^2\) com \(x_{\max}=10\), contando células visitadas por pelo menos uma trajetória.
- Esperado: \(IREA>0\) e crescente com \(1-B\).

Métricas secundárias: número de atratores, limiar \(\theta(B)\), custo energético total, regret, informação mútua \(I(E;A)\).

## 3. Exclusões

- Trajetórias com valores NaN ou Inf.
- Trajetórias onde \(|x_i(t)| > 10^6\) ou \(|y_i(t)| > 10^6\) (divergência numérica).
- Trajetórias onde o integrador (Euler-Maruyama, dt=0.1) falha (exceção).
- Sementes com erro de integração.

## 4. Tamanho amostral

- **Piloto:** 5 níveis × 7 comparadores × 10 trajetórias × 10 sementes.
- **Final:** 5 níveis × 7 comparadores × 1000 trajetórias × 30 sementes.
- Justificativa: poder estatístico para detectar efeito médio d≥0.5 com α=0.05, β=0.20.

## 5. Parâmetros (congelados antes do teste final)

| Parâmetro | Valor | Justificativa |
|---|---|---|
| \(\alpha_{0,x}\) (symmetric) | 5.0 | Produção máxima (gene x) |
| \(\alpha_{0,y}\) (symmetric) | 5.0 | Produção máxima (gene y) |
| \(\alpha_{0,x}\) (asymmetric) | 5.0 | Produção máxima (gene x) |
| \(\alpha_{0,y}\) (asymmetric) | 3.0 | Produção reduzida (gene y) |
| \(\beta\) (Hill) | 2.0 | Cooperatividade |
| \(\gamma\) | 1.0 | Taxa de degradação |
| \(\sigma_0\) | 0.3 | Ruído base |
| \(\varepsilon\) (piso de ruído) | 0.05 | Piso de ruído |
| \(\theta_0\) | 2.5 | Limiar base de classificação |
| \(\alpha\) (MUTARIC) | 2.0 | Sensibilidade do limiar adaptativo |
| dt | 0.1 | Passo de integração (Euler-Maruyama) |
| n_steps (piloto) | 300–500 | Duração da trajetória |
| n_steps (final) | 2000 | Duração da trajetória |
| grid (exaustiva) | 20–40 | Resolução do grid |
| K (grade IREA) | 20 | Resolução da grade \(K\times K\) |
| \(x_{\max}\) | 10.0 | Limite do espaço de fases |
| env_rate (slow) | 0.001 | Taxa de mudança ambiental lenta |
| env_rate (medium) | 0.01 | Taxa de mudança ambiental média |
| env_rate (fast) | 0.05 | Taxa de mudança ambiental rápida |

Estes parâmetros são congelados antes do teste final. Qualquer alteração posterior exigirá novo pré-registro.

## 6. Sementes computacionais (30)

Lista completa (gerador: `numpy.random.default_rng(seed)`):

```
42, 123, 456, 789, 1011, 1337, 2024, 2718, 3141, 4242,
5000, 5555, 6000, 6500, 7000, 7500, 8000, 8500, 9000, 9500,
10000, 10500, 11000, 11500, 12000, 12500, 13000, 13500, 14000, 14500
```

Arquivo: `data/metadata/seeds.json`.

## 7. Análise estatística

- Modelo misto com lote como efeito aleatório.
- Fatores fixos: genótipo (G), energia (B), ambiente (E), tempo (T).
- Interação principal: \(G \times B \times E\).
- Controle de múltiplos testes: Benjamini–Hochberg (FDR).
- Apresentação: tamanho de efeito (Cohen's d) + IC 95%.

Modelo:
\[
Y = \beta_0 + \beta_G G + \beta_B B + \beta_E E + \beta_{GB}GB + \beta_{BE}BE + \beta_{GE}GE + \beta_{GBE}GBE + u_{\text{lote}} + \epsilon.
\]

## 8. Critérios de sucesso e regra de decisão

**Regra lógica de falsificação:**

H1 será aceita se e somente se:
1. **Critério primário:** \(IREA > 0\) com \(p_{\text{FDR}} < 0.05\) e Cohen's \(d > 0.5\).
2. **Critérios secundários:** pelo menos **5 dos 7** critérios abaixo forem satisfeitos:
   - a. Baixa energia altera ≥2 componentes de \(P\).
   - b. A alteração supera simples desaceleração temporal.
   - c. A manipulação genética modifica a transformação.
   - d. O efeito se repete fora da distribuição de treinamento.
   - e. O resultado resiste a controles de dano celular geral.
   - f. Houver relação dose-resposta.
   - g. A política modificada produz vantagem de viabilidade ou economia de energia.

Se o critério primário não for satisfeito, H1 é rejeitada independentemente dos critérios secundários.

## 9. Conjunto de validação

- 20% das sementes reservadas para validação final (não usadas na exploração).
- Parâmetros congelados antes do teste final.

## 10. Reprodutibilidade

- Código versionado no GitHub (https://github.com/ebiossanto/GENE-BUDGET).
- Dependências fixadas em `requirements.txt` e `pyproject.toml`.
- CI (GitHub Actions) executa testes automaticamente.
- Dados brutos em `data/raw/` (sob demanda).
- Resultados em `results/`.
- Provas formais em `lean_project/` (Lean 4).

## Status

Rascunho preenchido. Pronto para submissão ao OSF.

### Checklist de submissão
- [ ] Criar projeto no OSF (https://osf.io).
- [ ] Anexar PREREGISTRATION.md e PREREGISTRATION_OSF.md como pré-registro.
- [ ] Anexar `data/metadata/seeds.json`.
- [ ] Registrar data e hora de submissão.
- [ ] Obter DOI do pré-registro.
- [ ] Atualizar CITATION.cff com o DOI.
- [ ] Congelar parâmetros (seção 5) antes do teste final.
- [ ] Criar tag imutável no GitHub no momento da submissão.
