# GENE-BUDGET — Modificação Genético-Bioenergética de Problemas Computacionais em Sistemas Vivos sob Insuficiência Energética

> **Status:** projeto de pesquisa em fase de fundação (mês 0). Repositório estruturado conforme o plano de pesquisa §10. Código de simulação (toggle switch, 7 comparadores, análise estatística) implementado e testado (25 testes passando).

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

Este projeto integra e adapta três repositórios próprios:

- **[redes-adaptativas-fluxo-energetico](https://github.com/ebiossanto/redes-adaptativas-fluxo-energetico)** — OTRA: redes adaptativas por fluxo de energia (lei \(\tau \dot g_e = g_e(\Delta\phi_e^2 - c - k g_e^{\gamma-1})\), Lyapunov, bifurcações, memória fracionária). Reinterpretada como modelo de regulação gênica, fluxo metabólico e conectividade funcional.
- **[IA-RESEARCH-MUTARIC](https://github.com/ebiossanto/IA-RESEARCH-MUTARIC)** — ricemotions/MUTARIC: estado ótimo \(S^*\), tensão, resíduo, limiar adaptativo \(\tau\), homeostase e retroalimentação. Adaptado: "emoção artificial" → estado fisiológico; carga de hardware → ATP/ADP; relações novas → estados regulatórios/rotas/respostas.
- **[-Laboratorio-Sistemas-Complexos](https://github.com/ebiossanto/-Laboratorio-Sistemas-Complexos)** — Terminal-Laboratório: entropia, proof complexity (g_T, tau-formulas), PPR, hardness separation via Z3/SMT, ordinal analysis até \(T_\omega\). Pertinente à **formalização e análise de complexidade** das transformações de problema (provas em Lean + verificação SMT com Z3). Ferramentas (z3-solver, pysat) já disponíveis.

## Engine (implementação de referência)

O diretório [`engine/`](engine/) contém o **GENE-BUDGET Engine**, um pacote Python publicável (`gene-budget`) que implementa o motor de otimização e degradação graciosa guiada por orçamento energético:

- **`core/`**: modelos imutáveis, operador \(M\), métricas (IREA, regret, entropia), monitor de telemetria.
- **`bio/`**: circuitos (toggle switch, repressilator, feed-forward loop) e simulador RK4 com varredura energética.
- **`edge/`**: controlador com histerese e poda/compressão.
- **`formal/`**: verificador de invariantes (grade + Z3 SMT) e certificados JSON com SHA-256.

Instalação e testes:

```bash
cd engine
pip install -e ".[dev,all]"
pytest           # 17 testes
ruff check src tests
mypy src/gene_budget
```

Consulte `engine/DEVELOPMENT.md`, `engine/docs/SCIENTIFIC_SPECIFICATION.md` e `engine/docs/API.md`.

## Estrutura do repositório

```
GENE-BUDGET/
├── README.md
├── CITATION.cff
├── LICENSE
├── PROTOCOL.md
├── PREREGISTRATION.md
├── PREREGISTRATION_OSF.md
├── CLAIMS_LEDGER.md
├── SETUP.md
├── docs/                # definições operacionais, modelo causal, etc.
├── formal/              # transformação de problema, proposições, provas, SMT
├── src/                 # código (grn, metabolism, otra, mutaric_adapter, statistics, formal_verification)
├── experiments/         # E01..E06
├── biological_protocols/
├── data/                # raw, processed, metadata
├── tests/
├── results/
├── papers/
├── scripts/
└── lean_project/        # provas formais (Lean 4)
```

## Como começar

```powershell
# 1. Clonar
git clone https://github.com/ebiossanto/GENE-BUDGET.git
cd GENE-BUDGET

# 2. Ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Dependências
pip install -r requirements.txt

# 4. Rodar testes
python -m pytest tests/

# 5. Rodar experimento E01
python experiments/E01_energy_levels/run_toggle.py

# 6. Verificação formal (Z3)
python scripts/run_formal_verification.py

# 7. Análise estatística
python scripts/analyze_full.py
```

## Documentos-chave

- `RESEARCH_PLAN.md` — plano completo de pesquisa (24 meses, 4 fases).
- `PROTOCOL.md` — protocolo experimental (preenchido).
- `PREREGISTRATION.md` — pré-registro (parâmetros congelados).
- `PREREGISTRATION_OSF.md` — versão final para submissão ao OSF.
- `CLAIMS_LEDGER.md` — tabela de evidências.
- `SETUP.md` — ferramentas e instalação.
- `docs/` — definições operacionais, modelo causal, fundamentos genéticos, hipóteses, limitações.
- `formal/smt_verification.md` — padrões SMT reutilizáveis.

## Licença

Este projeto está licenciado sob a **MIT License** — veja o ficheiro `LICENSE` para mais detalhes.

## Autoria

**Euzébio Soares dos Santos** — pesquisador principal.

---
*Projeto desenvolvido por Euzébio Soares dos Santos, 2026.*
