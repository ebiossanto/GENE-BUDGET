"""Os 7 comparadores da Fase I.

Cada comparador é uma política/variante de simulação. Todos retornam métricas agregadas.
"""

from __future__ import annotations

import numpy as np

from .simulation import simulate_trajectory
from .toggle_switch import classify_phenotype, production_rate, noise_level, euler_step


def _agg(trajs: list[dict]) -> dict:
    """Agrega métricas de várias trajetórias."""
    visited = [t["visited_states"] for t in trajs]
    attractors = [t["n_attractors"] for t in trajs]
    costs = [t["total_cost"] for t in trajs]
    finals = [t["final_phenotype"] for t in trajs]
    mis = [t.get("mutual_info", 0.0) for t in trajs]
    regs = [t.get("regret", 0.0) for t in trajs]
    return {
        "n_traj": len(trajs),
        "visited_states_mean": float(np.mean(visited)),
        "visited_states_std": float(np.std(visited)),
        "n_attractors_mean": float(np.mean(attractors)),
        "total_cost_mean": float(np.mean(costs)),
        "total_cost_std": float(np.std(costs)),
        "mutual_info_mean": float(np.mean(mis)),
        "regret_mean": float(np.mean(regs)),
        "final_A_frac": float(np.mean([1 if f == 0 else 0 for f in finals])),
        "final_B_frac": float(np.mean([1 if f == 1 else 0 for f in finals])),
    }


# ---------------------------------------------------------------------------
# 1. Rede fixa (sem adaptação: alpha constante, ruido constante)
# ---------------------------------------------------------------------------
def run_fixed(B, n_steps=2000, n_traj=50, seed0=0, genotype="symmetric", env_rate="medium", **kw):
    trajs = []
    for i in range(n_traj):
        t = simulate_trajectory(
            B=1.0, n_steps=n_steps, seed=seed0 + i,
            genotype=genotype, env_rate=env_rate,
            alpha0_x=5.0, alpha0_y=5.0, sigma0=0.3, **kw,
        )
        trajs.append(t)
    r = _agg(trajs)
    r["comparator"] = "fixed"
    r["B"] = B
    r["genotype"] = genotype
    r["env_rate"] = env_rate
    return r


# ---------------------------------------------------------------------------
# 2. Rede adaptativa OTRA (alpha escala com B, ruido aumenta com 1-B)
# ---------------------------------------------------------------------------
def run_otra(B, n_steps=2000, n_traj=50, seed0=0, genotype="symmetric", env_rate="medium", **kw):
    trajs = []
    for i in range(n_traj):
        t = simulate_trajectory(B=B, n_steps=n_steps, seed=seed0 + i,
                               genotype=genotype, env_rate=env_rate, **kw)
        trajs.append(t)
    r = _agg(trajs)
    r["comparator"] = "otra"
    r["B"] = B
    r["genotype"] = genotype
    r["env_rate"] = env_rate
    return r


# ---------------------------------------------------------------------------
# 3. Rede adaptativa sem memória (igual OTRA, mas sem histerese: reset estado)
# ---------------------------------------------------------------------------
def run_no_memory(B, n_steps=2000, n_traj=50, seed0=0, genotype="symmetric", env_rate="medium", **kw):
    from .toggle_switch import GENOTYPES, ENV_RATES, generate_environment
    alpha0_x, alpha0_y = GENOTYPES.get(genotype, GENOTYPES["symmetric"])
    rate = ENV_RATES.get(env_rate, ENV_RATES["medium"])
    trajs = []
    for i in range(n_traj):
        rng = np.random.default_rng(seed0 + i)
        env_seq = generate_environment(n_steps, rate, rng)
        block = n_steps // 4
        xs_all, ys_all, phens_all, costs_all, envs_all = [], [], [], [], []
        x, y = 1.0, 1.0
        for _ in range(4):
            x, y = 1.0, 1.0
            for t in range(block):
                env = float(env_seq[len(xs_all)])
                x, y = euler_step(x, y, B, 0.1, rng, env=env,
                                  alpha0_x=alpha0_x, alpha0_y=alpha0_y, **kw)
                xs_all.append(x)
                ys_all.append(y)
                phens_all.append(classify_phenotype(x, y))
                costs_all.append((x + y) * (1 - B + 0.1))
                envs_all.append(env)
        xs = np.array(xs_all)
        ys = np.array(ys_all)
        phens = np.array(phens_all)
        costs = np.array(costs_all)
        envs = np.array(envs_all)
        # mutual info
        try:
            from src.statistics.information import mutual_information
            mi = mutual_information(envs, phens)
        except Exception:
            mi = 0.0
        from src.statistics.information import regret as regret_fn
        mean_cost_per_phen = {}
        for p in set(phens[phens >= 0]):
            mask = phens == p
            if mask.any():
                mean_cost_per_phen[p] = float(costs[mask].mean())
        if mean_cost_per_phen:
            u_opt = min(mean_cost_per_phen.values())
            u_chosen = mean_cost_per_phen.get(int(phens[-1]), u_opt)
            reg = regret_fn(u_opt, u_chosen)
        else:
            reg = 0.0
        trajs.append({
            "B": B,
            "x": xs,
            "y": ys,
            "phenotypes": phens,
            "costs": costs,
            "env": envs,
            "visited_states": len(set(zip(np.round(xs, 1), np.round(ys, 1)))),
            "n_attractors": len(set(phens[phens >= 0])),
            "total_cost": float(costs.sum() * 0.1),
            "final_phenotype": int(phens[-1]),
            "mutual_info": mi,
            "regret": reg,
        })
    r = _agg(trajs)
    r["comparator"] = "no_memory"
    r["B"] = B
    r["genotype"] = genotype
    r["env_rate"] = env_rate
    return r


# ---------------------------------------------------------------------------
# 4. Rede com limiar MUTARIC (limiar adaptativo theta(B))
# ---------------------------------------------------------------------------
def run_mutaric_threshold(B, n_steps=2000, n_traj=50, seed0=0, genotype="symmetric", env_rate="medium", **kw):
    theta0 = 2.5
    alpha = 2.0
    theta = theta0 + alpha * (1 - B)
    trajs = []
    for i in range(n_traj):
        t = simulate_trajectory(B=B, n_steps=n_steps, seed=seed0 + i,
                               genotype=genotype, env_rate=env_rate, threshold=theta, **kw)
        trajs.append(t)
    r = _agg(trajs)
    r["comparator"] = "mutaric_threshold"
    r["B"] = B
    r["theta"] = theta
    r["genotype"] = genotype
    r["env_rate"] = env_rate
    return r


# ---------------------------------------------------------------------------
# 5. Busca exaustiva (enumera estados discretos, escolhe otimo)
# ---------------------------------------------------------------------------
def run_exhaustive(B, n_steps=2000, n_traj=50, seed0=0, grid=20, genotype="symmetric", env_rate="medium", **kw):
    # Enumera grid de estados (x,y) e escolhe o de menor custo energetico
    xs = np.linspace(0, 10, grid)
    ys = np.linspace(0, 10, grid)
    best = None
    best_cost = np.inf
    for x in xs:
        for y in ys:
            c = (x + y) * (1 - B + 0.1)
            if c < best_cost:
                best_cost = c
                best = (x, y)
    # Simula trajetoria convergindo para o otimo
    trajs = []
    for i in range(n_traj):
        # Trajetoria deterministica em direcao ao otimo (com pequeno ruido)
        rng = np.random.default_rng(seed0 + i)
        path_x = np.linspace(1.0, best[0], n_steps)
        path_y = np.linspace(1.0, best[1], n_steps)
        phens = np.array([classify_phenotype(a, b) for a, b in zip(path_x, path_y)])
        costs = np.array([(a + b) * (1 - B + 0.1) for a, b in zip(path_x, path_y)])
        trajs.append({
            "B": B,
            "x": path_x,
            "y": path_y,
            "phenotypes": phens,
            "costs": costs,
            "visited_states": len(set(zip(np.round(path_x, 1), np.round(path_y, 1)))),
            "n_attractors": len(set(phens[phens >= 0])),
            "total_cost": float(costs.sum() * 0.1),
            "final_phenotype": int(phens[-1]),
        })
    r = _agg(trajs)
    r["comparator"] = "exhaustive"
    r["B"] = B
    r["optimum"] = best
    r["genotype"] = genotype
    r["env_rate"] = env_rate
    return r


# ---------------------------------------------------------------------------
# 6. Aleatoria
# ---------------------------------------------------------------------------
def run_random(B, n_steps=2000, n_traj=50, seed0=0, genotype="symmetric", env_rate="medium", **kw):
    trajs = []
    for i in range(n_traj):
        rng = np.random.default_rng(seed0 + i)
        xs = rng.uniform(0, 10, n_steps)
        ys = rng.uniform(0, 10, n_steps)
        phens = np.array([classify_phenotype(a, b) for a, b in zip(xs, ys)])
        costs = np.array([(a + b) * (1 - B + 0.1) for a, b in zip(xs, ys)])
        trajs.append({
            "B": B,
            "x": xs,
            "y": ys,
            "phenotypes": phens,
            "costs": costs,
            "visited_states": len(set(zip(np.round(xs, 1), np.round(ys, 1)))),
            "n_attractors": len(set(phens[phens >= 0])),
            "total_cost": float(costs.sum() * 0.1),
            "final_phenotype": int(phens[-1]),
        })
    r = _agg(trajs)
    r["comparator"] = "random"
    r["B"] = B
    r["genotype"] = genotype
    r["env_rate"] = env_rate
    return r


# ---------------------------------------------------------------------------
# 7. Otima (programacao dinamica simplificada: greedy em direcao ao otimo de custo)
# ---------------------------------------------------------------------------
def run_optimal(B, n_steps=2000, n_traj=50, seed0=0, genotype="symmetric", env_rate="medium", **kw):
    return run_exhaustive(B, n_steps=n_steps, n_traj=n_traj, seed0=seed0, grid=40,
                          genotype=genotype, env_rate=env_rate, **kw) | {"comparator": "optimal"}


COMPARATORS = {
    "fixed": run_fixed,
    "otra": run_otra,
    "no_memory": run_no_memory,
    "mutaric_threshold": run_mutaric_threshold,
    "exhaustive": run_exhaustive,
    "random": run_random,
    "optimal": run_optimal,
}


def run_all_comparators(B, n_steps=1000, n_traj=20, seed0=0, genotype="symmetric", env_rate="medium"):
    """Roda todos os 7 comparadores para um nivel de energia B."""
    results = []
    for name, fn in COMPARATORS.items():
        r = fn(B, n_steps=n_steps, n_traj=n_traj, seed0=seed0,
               genotype=genotype, env_rate=env_rate)
        results.append(r)
    return results
