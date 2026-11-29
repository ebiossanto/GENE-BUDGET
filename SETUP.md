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
| MiKTeX (pdflatex) | 🔄 instalando via choco | `choco install miktex -y` (como admin) |
| TinyTeX (alternativa) | — | https://yihui.org/tinytex/ |

## Para biologia (fases II–IV)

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
