# Verificação formal via SMT (Z3)

O repositório **Laboratório de Sistemas Complexos** oferece ferramentas de proof complexity e hardness separation via Z3/SMT. No GENE-BUDGET, podem ser usadas para:

- Verificar propriedades de complexidade da transformação \(P\to P'\) (ex.: número de estados acessíveis, limiares).
- Formalizar restrições (ex.: \(B_t\in[0,1]\), \(|\mathcal{S}_{\text{acessível}}|\le |\mathcal{S}_{\text{total}}|\)) e checar satisfatibilidade.
- Complementar as provas em Lean 4 com verificação automática de lemas aritméticos.

## Uso

```python
from z3 import *
# Exemplo: verificar que IREA in [0,1] quando accessible_B <= accessible_high
aB, aH = Reals("aB aH")
s = Solver()
s.add(aH > 0, aB >= 0, aB <= aH)
irea = 1 - aB/aH
s.add(Or(irea < 0, irea > 1))
print("unsat => IREA in [0,1]:", s.check() == unsat)
```

## Referência
- Laboratório clonado em `D:\Laboratorio-Sistemas-Complexos`.
- Scripts relevantes: `gk_theta_smt_z3.py`, `gk_sat_tau_generator.py`.
