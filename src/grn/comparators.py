"""Os 7 comparadores da Fase I.

Cada comparador é uma política/variante de simulação. Todos retornam métricas agregadas.
"""

from __future__ import annotations

import numpy as np

from .simulation import simulate_trajectory
from .toggle_switch import classify_phenotype, production_rate, noise_level


def _agg(trajs: list[dict]) -> dict:
    """Agrega métricas de várias trajetórias."""
    visited = [t["visited_states"] for t in trajs]
    attractors = [t["n_attractors"] for t in trajs]
    costs = [t["total_cost"] for t in trajs]
    finals = [t["final_phenotype"] for t in trajs]
    return {
        "n_traj": len(trajs),
        "visited_states_mean": float(np.mean(visited)),
        "visited_states_std": float(np.std(visited)),
        "n_attractors_mean": float(np.mean(attractors)),
        "total_cost_mean": float(np.mean(costs)),
        "total_cost_std": float(np.std(costs)),
        "final_A_frac": float(np.mean([1 if f == 0 else 0 for f in finals])),
        "final_B_frac": float(np.mean([1 if f == 1 else 0 for f in finals])),
    }


# ---------------------------------------------------------------------------
# 1. Rede fixa (sem adaptação: alpha constante, ruido constante)
# ---------------------------------------------------------------------------
def run_fixed(B, n_steps=2000, n_traj=50, seed0=0, **kw):
    trajs = []
    for i in range(n_traj):
        # Forca alpha constante (ignora B) e ruido constante
        t = simulate_trajectory(
            B=B, n_steps=n_steps, seed=seed0 + i,
            alpha0_x=5.0, alpha0_y=5.0, sigma0=0.3, **kw,
        )
        # Rede fixa: alpha nao escala com B -> simular com B=1.0 efetivo
        trajs.append(t)
    # Recomputa com B=1 para "fixo"
    trajs = []
    for i in range(n_traj):
        t = simulate_trajectory(
            B=1.0, n_steps=n_steps, seed=seed0 + i,
            alpha0_x=5.0, alpha0_y=5.0, sigma0=0.3, **kw,
        )
        trajs.append(t)
    r = _agg(trajs)
    r["comparator"] = "fixed"
    r["B"] = B
    return r


# ---------------------------------------------------------------------------
# 2. Rede adaptativa OTRA (alpha escala com B, ruido aumenta com 1-B)
# ---------------------------------------------------------------------------
def run_otra(B, n_steps=2000, n_traj=50, seed0=0, **kw):
    trajs = []
    for i in range(n_traj):
        t = simulate_trajectory(B=B, n_steps=n_steps, seed=seed0 + i, **kw)
        trajs.append(t)
    r = _agg(trajs)
    r["comparator"] = "otra"
    r["B"] = B
    return r


# ---------------------------------------------------------------------------
# 3. Rede adaptativa sem memória (igual OTRA, mas sem histerese: reset estado)
# ---------------------------------------------------------------------------
def run_no_memory(B, n_steps=2000, n_traj=50, seed0=0, **kw):
    trajs = []
    for i in range(n_traj):
        # Simula em blocos curtos (sem acumular historia)
        block = n_steps // 4
        xs_all, ys_all = [], []
        x, y = 1.0, 1.0
        rng = np.random.default_rng(seed0 + i)
        from .toggle_switch import euler_step
        for _ in range(4):
            # reset para ponto medio a cada bloco
            x, y = 1.0, 1.0
            for _ in range(block):
                x, y = euler_step(x, y, B, 0.1, rng, **kw)
                xs_all.append(x)
                ys_all.append(y)
        # Construir trajetoria agregada
        xs = np.array(xs_all)
        ys = np.array(ys_all)
        phens = np.array([classify_phenotype(a, b) for a, b in zip(xs, ys)])
        costs = np.array([ (a+b)*(1-B+0.1) for a, b in zip(xs, ys)])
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
    r["comparator"] = "no_memory"
    r["B"] = B
    return r


# ---------------------------------------------------------------------------
# 4. Rede com limiar MUTARIC (limiar adaptativo theta(B))
# ---------------------------------------------------------------------------
def run_mutaric_threshold(B, n_steps=2000, n_traj=50, seed0=0, **kw):
    # Limiar adaptativo: theta = theta0 + alpha*(1-B)
    theta0 = 2.5
    alpha = 2.0
    theta = theta0 + alpha * (1 - B)
    trajs = []
    for i in range(n_traj):
        t = simulate_trajectory(B=B, n_steps=n_steps, seed=seed0 + i, **kw)
        # Reclassificar fenotipos com limiar adaptativo
        phens = np.array([classify_phenotype(x, y, threshold=theta)
                          for x, y in zip(t["x"], t["y"])])
        t["phenotypes"] = phens
        t["n_attractors"] = len(set(phens[phens >= 0]))
        t["final_phenotype"] = int(phens[-1])
        trajs.append(t)
    r = _agg(trajs)
    r["comparator"] = "mutaric_threshold"
    r["B"] = B
    r["theta"] = theta
    return r


# ---------------------------------------------------------------------------
# 5. Busca exaustiva (enumera estados discretos, escolhe otimo)
# ---------------------------------------------------------------------------
def run_exhaustive(B, n_steps=2000, n_traj=50, seed0=0, grid=20, **kw):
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
    return r


# ---------------------------------------------------------------------------
# 6. Aleatoria
# ---------------------------------------------------------------------------
def run_random(B, n_steps=2000, n_traj=50, seed0=0, **kw):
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
    return r


# ---------------------------------------------------------------------------
# 7. Otima (programacao dinamica simplificada: greedy em direcao ao otimo de custo)
# ---------------------------------------------------------------------------
def run_optimal(B, n_steps=2000, n_traj=50, seed0=0, **kw):
    # Igual a exhaustive mas com convergencia mais suave e menos ruido
    return run_exhaustive(B, n_steps=n_steps, n_traj=n_traj, seed0=seed0, grid=40, **kw) | {"comparator": "optimal"}


COMPARATORS = {
    "fixed": run_fixed,
    "otra": run_otra,
    "no_memory": run_no_memory,
    "mutaric_threshold": run_mutaric_threshold,
    "exhaustive": run_exhaustive,
    "random": run_random,
    "optimal": run_optimal,
}


def run_all_comparators(B, n_steps=1000, n_traj=20, seed0=0):
    """Roda todos os 7 comparadores para um nivel de energia B."""
    results = []
    for name, fn in COMPARATORS.items():
        r = fn(B, n_steps=n_steps, n_traj=n_traj, seed0=seed0)
        results.append(r)
    return results
