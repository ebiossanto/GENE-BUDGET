"""Análise de histerese: recuperação após restauração de energia (Fase IV / E06)."""

from __future__ import annotations

import numpy as np

from .toggle_switch import euler_step, classify_phenotype, GENOTYPES, ENV_RATES, generate_environment
from .simulation import simulate_trajectory


def simulate_hysteresis(
    B_high: float = 1.0,
    B_low: float = 0.3,
    n_high1: int = 500,
    n_low: int = 500,
    n_high2: int = 500,
    dt: float = 0.1,
    seed: int = 0,
    genotype: str = "symmetric",
    env_rate: str = "medium",
) -> dict:
    """Simula queda e recuperação de energia, medindo histerese.

    Sequência: B_high (n_high1) -> B_low (n_low) -> B_high (n_high2).
    Mede se o estado final difere do estado inicial.
    """
    rng = np.random.default_rng(seed)
    alpha0_x, alpha0_y = GENOTYPES.get(genotype, GENOTYPES["symmetric"])
    rate = ENV_RATES.get(env_rate, ENV_RATES["medium"])

    # Gerar ambiente para toda a sequência
    total = n_high1 + n_low + n_high2
    env_seq = generate_environment(total, rate, rng)

    # Estado inicial
    x, y = 1.0, 1.0
    xs, ys, bs, phens = [], [], [], []

    t = 0
    # Fase 1: B high
    for _ in range(n_high1):
        env = float(env_seq[t])
        xs.append(x); ys.append(y); bs.append(B_high)
        phens.append(classify_phenotype(x, y))
        x, y = euler_step(x, y, B_high, dt, rng, env=env,
                          alpha0_x=alpha0_x, alpha0_y=alpha0_y)
        t += 1
    state_after_high1 = (x, y)

    # Fase 2: B low
    for _ in range(n_low):
        env = float(env_seq[t])
        xs.append(x); ys.append(y); bs.append(B_low)
        phens.append(classify_phenotype(x, y))
        x, y = euler_step(x, y, B_low, dt, rng, env=env,
                          alpha0_x=alpha0_x, alpha0_y=alpha0_y)
        t += 1
    state_after_low = (x, y)

    # Fase 3: B high (recuperação)
    for _ in range(n_high2):
        env = float(env_seq[t])
        xs.append(x); ys.append(y); bs.append(B_high)
        phens.append(classify_phenotype(x, y))
        x, y = euler_step(x, y, B_high, dt, rng, env=env,
                          alpha0_x=alpha0_x, alpha0_y=alpha0_y)
        t += 1
    state_final = (x, y)

    xs = np.array(xs)
    ys = np.array(ys)
    bs = np.array(bs)
    phens = np.array(phens)

    # Histerese: distância euclidiana entre estado final e estado inicial (1,1)
    hysteresis_dist = float(np.sqrt((state_final[0] - 1.0) ** 2 + (state_final[1] - 1.0) ** 2))

    # Comparação: estado após low vs estado final
    recovery_dist = float(np.sqrt((state_final[0] - state_after_low[0]) ** 2 +
                                  (state_final[1] - state_after_low[1]) ** 2))

    # Fenótipos
    phen_initial = classify_phenotype(1.0, 1.0)
    phen_final = classify_phenotype(state_final[0], state_final[1])
    phen_low = classify_phenotype(state_after_low[0], state_after_low[1])

    return {
        "B_high": B_high,
        "B_low": B_low,
        "genotype": genotype,
        "env_rate": env_rate,
        "state_initial": (1.0, 1.0),
        "state_after_high1": state_after_high1,
        "state_after_low": state_after_low,
        "state_final": state_final,
        "hysteresis_dist": hysteresis_dist,
        "recovery_dist": recovery_dist,
        "phen_initial": phen_initial,
        "phen_low": phen_low,
        "phen_final": phen_final,
        "hysteresis": phen_final != phen_initial,
        "x": xs,
        "y": ys,
        "B": bs,
        "phenotypes": phens,
    }


def run_hysteresis_experiment(
    n_seeds: int = 10,
    seed0: int = 0,
    genotype: str = "symmetric",
    env_rate: str = "medium",
) -> list[dict]:
    """Roda experimento de histerese para várias sementes."""
    results = []
    for i in range(n_seeds):
        r = simulate_hysteresis(seed=seed0 + i, genotype=genotype, env_rate=env_rate)
        results.append({
            "seed": seed0 + i,
            "genotype": genotype,
            "env_rate": env_rate,
            "hysteresis_dist": r["hysteresis_dist"],
            "recovery_dist": r["recovery_dist"],
            "phen_initial": r["phen_initial"],
            "phen_low": r["phen_low"],
            "phen_final": r["phen_final"],
            "hysteresis": r["hysteresis"],
        })
    return results
