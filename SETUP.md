# SETUP.md — Ferramentas necessárias

## Obrigatórias

| Ferramenta | Versão | Status | Instalação |
|------------|--------|--------|------------|
| Git | ≥2.40 | ✅ | https://git-scm.com |
| Python | ≥3.10 | ✅ 3.15 | https://www.python.org |
| pytest | ≥8 | ✅ | `pip install pytest` |
| NumPy/SciPy/Matplotlib | — | ✅ | `pip install -r requirements.txt` |
| GitHub CLI (gh) | ≥2.0 | ✅ | https://cli.github.com |
| Lean 4 + Lake | ≥4.8 | ✅ 4.36 | https://leanprover.github.io/lean4/doc/setup.html |

## Para papers (LaTeX)

| Ferramenta | Status | Instalação |
|------------|--------|------------|
| MiKTeX/TinyTeX (pdflatex) | ✅ (TinyTeX 2026.11) | `C:\TinyTeX\TinyTeX\bin\windows` (no PATH do usuário) |

## Para formalização e análise de complexidade

| Ferramenta | Uso | Status |
|------------|-----|--------|
| Z3 (z3-solver) | Hardness separation, verificação SMT de propriedades | ✅ 5.4.1 |
| PySAT (pysat) | SAT/DRAT, proof complexity | ✅ |
| Laboratório de Sistemas Complexos | Referência (clonado em `D:\Laboratorio-Sistemas-Complexos`) | ✅ |

| Ferramenta | Uso | Status |
|------------|-----|--------|
| R (≥4.3) | estatística | a instalar |
| RStudio | IDE | a instalar |
| Python (scikit-learn, statsmodels) | ML/estatística | a instalar |
| COBRApy | FBA/metabolismo | a instalar |
| Open Science Framework (OSF) | pré-registro | web |

## Verificação rápida

```powershell
git --version
python --version
pytest --version
lean --version
lake --version
gh --version
pdflatex --version
```

## Ambiente virtual (Python)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[test,dev]"
```
