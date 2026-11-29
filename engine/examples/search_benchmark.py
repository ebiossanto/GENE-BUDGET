"""Exemplo: benchmark H0/H1 (search)."""

from gene_budget.search import run_benchmark

for budget in (1.0, 0.75, 0.5, 0.3, 0.15):
    r = run_benchmark(n=15, budget=budget)
    print(
        f"B={budget:.2f} | H0 nós={r.h0_nodes:4d} custo={r.h0_cost:5.1f} | "
        f"H1 nós={r.h1_nodes:4d} custo={r.h1_cost:5.1f} | "
        f"IREA={r.irea:5.2f} regret={r.regret:4.2f}"
    )
