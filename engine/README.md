# GENE-BUDGET Engine

Implementação de referência do **Motor de Otimização e Degradação Graciosa Guiada por Orçamento Energético**, derivada do repositório GENE-BUDGET.

## Escopo

O motor transforma um problema efetivo `P=(S,V,U,epsilon,Tmax)` em uma política executável `P'` quando o orçamento normalizado `B` cai. A transformação combina poda, alteração de limiar, compressão, memória e abandono controlado. A biblioteca contém dois perfis:

1. **Bio**: circuitos regulatórios acoplados a disponibilidade de energia e varredura de atratores.
2. **Edge**: controlador de complexidade para busca, IA local, robótica e sistemas embarcados.

O software **não prova P=NP**, não equipara ATP a passo de máquina e não fornece garantia biológica sem calibração experimental.

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev,all]"
pytest
```

## Exemplo rápido

```python
from gene_budget import BudgetSolver, EffectiveProblem

p = EffectiveProblem(state_count=1000, error_tolerance=0.02, time_horizon=10.0)
solver = BudgetSolver()
policy, transformed, event = solver.transform(p, budget=0.30)
print(policy)
print(transformed)
print(event.to_json())
```

Consulte `DEVELOPMENT.md`, `docs/SCIENTIFIC_SPECIFICATION.md` e `docs/API.md`.
