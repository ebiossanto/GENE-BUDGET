"""Simulação estocástica do toggle switch (Euler-Maruyama)."""

from __future__ import annotations

import numpy as np

from .toggle_switch import euler_step, classify_phenotype, energy_cost


def simulate_trajectory(
    B: float,
    n_steps: int = 2000,
    dt: float = 0.1,
    x0: float = 1.0,
    y0: float = 1.0,
    seed: int = 0,
    **kwargs,
) -> dict:
    """Simula uma trajetória do toggle switch.

    Retorna dict com arrays x, y, phenotypes, costs, e métricas.
    """
    rng = np.random.default_rng(seed)
    xs = np.zeros(n_steps)
    ys = np.zeros(n_steps)
    phens = np.zeros(n_steps, dtype=int)
    costs = np.zeros(n_steps)

    x, y = x0, y0
    for t in range(n_steps):
        xs[t] = x
        ys[t] = y
        phens[t] = classify_phenotype(x, y)
        costs[t] = energy_cost(x, y, B)
        x, y = euler_step(x, y, B, dt, rng, **kwargs)

    # Métricas
    visited_states = len(set(zip(np.round(xs, 1), np.round(ys, 1))))
    phenotypes_visited = set(phens[phens >= 0])
    n_attractors = len(phenotypes_visited)
    total_cost = float(costs.sum() * dt)

    return {
        "B": B,
        "x": xs,
        "y": ys,
        "phenotypes": phens,
        "costs": costs,
        "visited_states": visited_states,
        "n_attractors": n_attractors,
        "total_cost": total_cost,
        "final_phenotype": int(phens[-1]),
    }
