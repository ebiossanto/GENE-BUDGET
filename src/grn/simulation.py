"""Simulação estocástica do toggle switch (Euler-Maruyama)."""

from __future__ import annotations

import numpy as np

from .toggle_switch import (
    euler_step, classify_phenotype, energy_cost,
    GENOTYPES, ENV_RATES, generate_environment,
)


def simulate_trajectory(
    B: float,
    n_steps: int = 2000,
    dt: float = 0.1,
    x0: float = 1.0,
    y0: float = 1.0,
    seed: int = 0,
    genotype: str = "symmetric",
    env_rate: str = "medium",
    threshold: float = 2.5,
    **kwargs,
) -> dict:
    """Simula uma trajetória do toggle switch.

    Suporta genótipo (symmetric/asymmetric) e ambiente dinâmico (slow/medium/fast).
    """
    rng = np.random.default_rng(seed)
    alpha0_x, alpha0_y = GENOTYPES.get(genotype, GENOTYPES["symmetric"])
    rate = ENV_RATES.get(env_rate, ENV_RATES["medium"])
    env_seq = generate_environment(n_steps, rate, rng)

    xs = np.zeros(n_steps)
    ys = np.zeros(n_steps)
    phens = np.zeros(n_steps, dtype=int)
    costs = np.zeros(n_steps)
    envs = np.zeros(n_steps)

    x, y = x0, y0
    for t in range(n_steps):
        env = float(env_seq[t])
        xs[t] = x
        ys[t] = y
        phens[t] = classify_phenotype(x, y, threshold=threshold)
        costs[t] = energy_cost(x, y, B)
        envs[t] = env
        x, y = euler_step(x, y, B, dt, rng, env=env,
                          alpha0_x=alpha0_x, alpha0_y=alpha0_y)

    visited_states = len(set(zip(np.round(xs, 1), np.round(ys, 1))))
    phenotypes_visited = set(phens[phens >= 0])
    n_attractors = len(phenotypes_visited)
    total_cost = float(costs.sum() * dt)

    # Informação mútua I(E;A)
    try:
        from src.statistics.information import mutual_information_knn as _mi
        mi = _mi(envs, phens.astype(float))
    except Exception:
        try:
            from src.statistics.information import mutual_information as _mi
            mi = _mi(envs, phens)
        except Exception:
            mi = 0.0

    # Regret: custo do fenótipo escolhido vs ótimo (fenótipo de menor custo)
    # Ótimo = fenótipo com menor expressão média
    mean_cost_per_phen = {}
    for p in set(phens[phens >= 0]):
        mask = phens == p
        if mask.any():
            mean_cost_per_phen[p] = float(costs[mask].mean())
    if mean_cost_per_phen:
        u_opt = min(mean_cost_per_phen.values())
        u_chosen = mean_cost_per_phen.get(int(phens[-1]), u_opt)
        from src.statistics.information import regret as _regret
        reg = _regret(u_opt, u_chosen)
    else:
        reg = 0.0

    return {
        "B": B,
        "genotype": genotype,
        "env_rate": env_rate,
        "x": xs,
        "y": ys,
        "phenotypes": phens,
        "costs": costs,
        "env": envs,
        "visited_states": visited_states,
        "n_attractors": n_attractors,
        "total_cost": total_cost,
        "final_phenotype": int(phens[-1]),
        "mutual_info": mi,
        "regret": reg,
    }
