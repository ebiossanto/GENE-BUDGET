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

## Padrões reutilizáveis (de `gk_theta_smt_z3.py`)

1. **Fallback de importação:**
   ```python
   try:
       from z3 import *
       Z3_AVAILABLE = True
   except ImportError:
       Z3_AVAILABLE = False
   ```

2. **Construção de solver com constraints:**
   ```python
   s = Solver()
   s.add(x > 0, x <= 1)
   ```

3. **Verificação de validade (UNSAT = propriedade válida):**
   ```python
   s.add(Not(propriedade))  # negar a propriedade
   valid = (s.check() == unsat)
   ```

4. **Variáveis tipadas:**
   ```python
   x = Real("x")      # contínuo
   b = Bool("b")      # booleano
   n = Int("n")       # inteiro
   ```

5. **Relatório JSON:** serializar resultados com `json.dump(..., indent=2)`.

## Implementação no GENE-BUDGET

Ver `src/formal_verification/lemmas.py` — 6 lemas verificados (todos VALID):
- `irea_bounds`, `irea_monotonicity`, `regret_nonneg`, `resilience_positivity`, `threshold_range`, `abv_positivity`.

Rodar: `python scripts/run_formal_verification.py`.
