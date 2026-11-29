# PREREGISTRATION.md — Pré-registro (Fase I)

> A ser submetido ao Open Science Framework (OSF) antes da análise final.
> Status: rascunho preenchido (a confirmar e submeter).

## 1. Hipótese primária

**H1:** A redução do orçamento energético \(B\) modifica o problema computacional efetivo enfrentado pelo sistema vivo, e não apenas desacelera sua execução.

Formalmente: \(\mathcal{M}_{G,B,H,E}(P)=P'\neq P\) quando \(B<B_{\text{alto}}\), por combinação de poda, limiar, compressão, memória, aproximação e abandono.

## 2. Métrica primária

**IREA (Índice de Redução do Espaço Acessível):**
\[
IREA = 1 - \frac{|\mathcal{S}_{\text{acessível}}(B)|}{|\mathcal{S}_{\text{acessível}}(B_{\text{alto}})|}.
\]
Esperado: \(IREA>0\) e crescente com \(1-B\).

Métricas secundárias: número de atratores, limiar \(\theta(B)\), custo energético total, regret, informação mútua \(I(E;A)\).

## 3. Exclusões

- Trajetórias com valores NaN ou Inf.
- Trajetórias onde o sistema não convergiu (divergência numérica).
- Sementes com erro de integração.

## 4. Tamanho amostral

- **Piloto:** 5 níveis × 7 comparadores × 10 trajetórias × 10 sementes.
- **Final:** 5 níveis × 7 comparadores × 1000 trajetórias × 30 sementes.
- Justificativa: poder estatístico para detectar efeito médio d≥0.5 com α=0.05, β=0.20.

## 5. Parâmetros (congelados antes do teste final)

| Parâmetro | Valor | Justificativa |
|---|---|---|
| \(\alpha_{0,x}, \alpha_{0,y}\) | 5.0 | Produção máxima |
| \(\beta\) | 2.0 | Cooperatividade |
| \(\gamma\) | 1.0 | Degradação |
| \(\sigma_0\) | 0.3 | Ruído base |
| \(\varepsilon\) (ruído) | 0.05 | Piso de ruído |
| \(\theta_0\) | 2.5 | Limiar base |
| \(\alpha\) (MUTARIC) | 2.0 | Sensibilidade do limiar |
| dt | 0.1 | Passo de integração |
| n_steps (piloto) | 500–2000 | Duração |
| grid (exaustiva) | 20–40 | Resolução |

Estes parâmetros serão congelados antes do teste final. Qualquer alteração posterior exigirá novo pré-registro.

## 6. Análise estatística

- Modelo misto com lote como efeito aleatório.
- Fatores fixos: genótipo (G), energia (B), ambiente (E), tempo (T).
- Interação principal: \(G \times B \times E\).
- Controle de múltiplos testes: Benjamini–Hochberg (FDR).
- Apresentação: tamanho de efeito (Cohen's d) + IC 95%.
- Software: Python (scipy, statsmodels).

## 7. Critérios de sucesso

A hipótese H1 será sustentada se (§7.3):
1. Baixa energia alterar ≥2 componentes de \(P\).
2. A alteração superar simples desaceleração temporal.
3. A manipulação genética modificar a transformação.
4. O efeito se repetir fora da distribuição de treinamento.
5. O resultado resistir a controles de dano celular geral.
6. Houver relação dose-resposta.
7. A política modificada produzir vantagem de viabilidade ou economia de energia.

## 8. Sementes computacionais

- Sementes base: 42, 123, 456, 789, 1011, ... (30 sementes).
- Gerador: `numpy.random.default_rng(seed)`.
- Todas as sementes serão registradas no repositório (`data/metadata/seeds.json`).

## 9. Conjunto de validação

- 20% das sementes reservadas para validação final (não usadas na exploração).
- Parâmetros congelados antes do teste final.

## 10. Reprodutibilidade

- Código versionado no GitHub (https://github.com/ebiossanto/GENE-BUDGET).
- Dependências fixadas em `requirements.txt` e `pyproject.toml`.
- CI (GitHub Actions) executa testes automaticamente.
- Dados brutos em `data/raw/` (não versionados, disponíveis sob demanda).
- Resultados em `results/`.

## Status

Rascunho preenchido. Pronto para submissão ao OSF.

### Checklist de submissão
- [ ] Criar projeto no OSF (https://osf.io).
- [ ] Anexar PREREGISTRATION.md como pré-registro.
- [ ] Registrar data e hora de submissão.
- [ ] Obter DOI do pré-registro.
- [ ] Atualizar CITATION.cff com o DOI.
- [ ] Congelar parâmetros (seção 5) antes do teste final.
