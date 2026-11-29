# API

## `BudgetSolver`

`transform(problem, budget)` retorna `(policy, transformed_problem, event)`.

## `EdgeController`

`current_policy()` consulta monitor, aplica histerese e emite evento. `adapt_search` injeta `budget_policy` na função decorada.

## `BioSimulator`

`run_stress_sweep(initial_conditions, t_end, dt)` integra o circuito para cada energia e agrupa estados finais por tolerância.

## `formal`

`verify_policy_invariants`, `verify_monotonicity_grid` e `make_certificate` produzem evidência auditável de propriedades do software.
