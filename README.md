# GENE-BUDGET — Modificação Genético-Bioenergética de Problemas Computacionais em Sistemas Vivos sob Insuficiência Energética

> **Status:** projeto de pesquisa em fase de fundação (mês 0). Repositório estruturado conforme o plano de pesquisa §10. Nenhum resultado experimental ainda; o código de simulação está em desenvolvimento.

## Pergunta central

> **Como um sistema vivo modifica o problema computacional que enfrenta quando seu orçamento energético é insuficiente para executar uma busca completa?**

A formulação rigorosa é:

> O DNA codifica componentes, restrições e mecanismos regulatórios; o ambiente fornece sinais e pressões; o metabolismo define os recursos disponíveis; e a dinâmica celular produz uma política fenotípica de busca, decisão e verificação.

O sistema vivo não enfrenta necessariamente um problema pronto e fixo. Ele pode modificar:

1. o conjunto de alternativas consideradas;
2. a resolução com que percebe o ambiente;
3. o limiar para aceitar uma resposta;
4. o tempo dedicado à busca;
5. a precisão da verificação;
6. a quantidade de paralelismo celular ou molecular;
7. a própria rede regulatória que controla a resposta.

## Hipótese central

**H0 (nula):** a redução de energia apenas torna mais lenta a execução do mesmo problema.

**H1 (alternativa):** a redução de energia modifica o problema efetivo, por uma combinação de:

\[
\mathcal{M} = \mathcal{Poda} + \mathcal{Limiar} + \mathcal{Compressão} + \mathcal{Memória} + \mathcal{Aproximação} + \mathcal{Abandono}.
\]

## Projetos-base (integração)

Este projeto integra e adapta dois repositórios próprios:

- **[redes-adaptativas-fluxo-energetico](https://github.com/ebiossanto/redes-adaptativas-fluxo-energetico)** — OTRA: redes adaptativas por fluxo de energia (lei \(\tau \dot g_e = g_e(\Delta\phi_e^2 - c - k g_e^{\gamma-1})\), Lyapunov, bifurcações, memória fracionária). Reinterpretada como modelo de regulação gênica, fluxo metabólico e conectividade funcional.
- **[IA-RESEARCH-MUTARIC](https://github.com/ebiossanto/IA-RESEARCH-MUTARIC)** — ricemotions/MUTARIC: estado ótimo \(S^*\), tensão, resíduo, limiar adaptativo \(\tau\), homeostase e retroalimentação. Adaptado: "emoção artificial" → estado fisiológico; carga de hardware → ATP/ADP; relações novas → estados regulatórios/rotas/respostas.
- **[-Laboratorio-Sistemas-Complexos](https://github.com/ebiossanto/-Laboratorio-Sistemas-Complexos)** — Terminal-Laboratório: entropia, proof complexity (g_T, tau-formulas), PPR, hardness separation via Z3/SMT, ordinal analysis até \(T_\omega\). Pertinente à **formalização e análise de complexidade** das transformações de problema (provas em Lean + verificação SMT com Z3). Ferramentas (z3-solver, pysat) já disponíveis.

## Estrutura do repositório

```
GENE-BUDGET/
├── README.md
├── CITATION.cff
├── LICENSE
├── PROTOCOL.md
├── PREREGISTRATION.md
├── CLAIMS_LEDGER.md
├── docs/                # definições operacionais, modelo causal, etc.
├── formal/              # transformação de problema, proposições, provas
├── src/                 # código (grn, metabolism, otra, mutaric_adapter, statistics)
├── experiments/         # E01..E06
├── biological_protocols/
├── data/                # raw, processed, metadata
├── tests/
├── results/
└── papers/
```

## Como começar

```powershell
# 1. Clonar
git clone https://github.com/ebiossanto/GENE-BUDGET.git
cd GENE-BUDGET

# 2. Ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Dependências (a definir em pyproject.toml)
pip install -r requirements.txt

# 4. Rodar testes
python -m pytest tests/
```

## Documentos-chave

- `RESEARCH_PLAN.md` — plano completo de pesquisa (24 meses, 4 fases).
- `PROTOCOL.md` — protocolo experimental (a ser preenchido).
- `PREREGISTRATION.md` — pré-registro (OSF) — a ser preenchido.
- `CLAIMS_LEDGER.md` — tabela de evidências (toda afirmação classificada).
- `docs/` — definições operacionais, modelo causal, fundamentos genéticos, hipóteses, limitações.

## Licença

A definir (recomendado: MIT ou CC-BY-4.0 para dados; código MIT).

---
*Projeto desenvolvido por Euzebio, 2026.*
