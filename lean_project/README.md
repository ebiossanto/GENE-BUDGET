# lean_project — Provas formais (Lean 4)

Projeto Lean 4 para formalização de proposições do GENE-BUDGET.

## Build

```bash
cd lean_project
lake build
```

## Estrutura

- `lakefile.lean` — configuração do projeto.
- `Main.lean` — ponto de entrada e re-exportação de teoremas.
- `GeneBudget/ProblemTransformation.lean` — transformação de problema, IREA, distorção.
- `GeneBudget/Hysteresis.lean` — histerese, limiar adaptativo.

## Teoremas formalizados

- `irea_le_1000`: IREA ≤ 1000 (permil).
- `irea_monotone`: monotonicidade de IREA.
- `irea_nonneg`: IREA não-negativo.
- `distortion_zero_iff`: distorção zero quando todas as diferenças são zero.
- `distortion_nonneg`: distorção não-negativa.
- `hysteresis_abundant_stable`: histerese em abundante-abundante é abundante.
- `no_direct_recovery`: histerese de crítico para abundante não é abundante.
- `theta_at_zero`: θ(0) = θ₀ + α.
- `theta_at_full`: θ(100) = θ₀.
```