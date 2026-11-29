"""Benchmark H0/H1 pré-registrado (v0.2).

H0: escassez apenas desacelera (busca completa, mais passos).
H1: escassez modifica o problema (beam/poda reduz espaço explorado, com custo de qualidade).
"""

from __future__ import annotations

from dataclasses import dataclass

from ..core.operator import BudgetSolver
from .astar import astar
from .beam import beam_search


def grid_neighbors(n: int):
    """Vizinhos de uma grade n×n (movimentos 4-direcionais com custo uniforme 1)."""

    def neighbors(node):
        x, y = node
        out = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n:
                out.append(((nx, ny), 1.0))
        return out

    return neighbors


def manhattan(a, b):
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))


@dataclass(frozen=True)
class BenchmarkResult:
    budget: float
    h0_nodes: int
    h0_cost: float
    h1_nodes: int
    h1_cost: float
    irea: float
    regret: float
    found: bool


def run_benchmark(
    n: int = 20,
    start=(0, 0),
    goal=None,
    budget: float = 0.3,
    solver: BudgetSolver | None = None,
) -> BenchmarkResult:
    """Roda benchmark H0 (A*) vs H1 (beam com largura derivada do orçamento)."""
    if goal is None:
        goal = (n - 1, n - 1)
    solver = solver or BudgetSolver()
    neighbors = grid_neighbors(n)
    h = lambda node: manhattan(node, goal)

    # H0: busca completa
    h0 = astar(start, goal, neighbors, h)

    # H1: beam com largura = max_branches do policy(budget)
    policy = solver.policy(budget)
    h1 = beam_search(start, goal, neighbors, h, beam_width=max(1, policy.max_branches))

    # Métricas
    irea = 1.0 - h1.nodes_expanded / max(1, h0.nodes_expanded)
    regret = max(0.0, h1.cost - h0.cost)
    return BenchmarkResult(
        budget=budget,
        h0_nodes=h0.nodes_expanded,
        h0_cost=h0.cost,
        h1_nodes=h1.nodes_expanded,
        h1_cost=h1.cost,
        irea=irea,
        regret=regret,
        found=h1.found,
    )
