"""Toggle switch de 2 genes acoplado à energia (Fase I).

Modelo clássico de Gardner et al. (2000), estendido com orçamento energético B,
genótipo e ambiente dinâmico.
"""

from __future__ import annotations

import numpy as np


GENOTYPES = {
    "symmetric": (5.0, 5.0),
    "asymmetric": (5.0, 3.0),
}

ENV_RATES = {
    "slow": 0.001,
    "medium": 0.01,
    "fast": 0.05,
}


def production_rate(alpha0: float, B: float, env: float = 1.0) -> float:
    """Taxa de produção acoplada à energia e ao ambiente."""
    return float(alpha0 * max(B, 1e-6) * env)


def noise_level(sigma0: float, B: float, eps: float = 0.05) -> float:
    return float(sigma0 * (1.0 - B + eps))


def toggle_rhs(
    x: float,
    y: float,
    B: float,
    env: float = 1.0,
    alpha0_x: float = 5.0,
    alpha0_y: float = 5.0,
    beta: float = 2.0,
    gamma: float = 1.0,
    sigma0: float = 0.3,
) -> tuple[float, float]:
    ax = production_rate(alpha0_x, B, env)
    ay = production_rate(alpha0_y, B, env)
    dx = ax / (1.0 + y ** beta) - gamma * x
    dy = ay / (1.0 + x ** beta) - gamma * y
    return dx, dy


def euler_step(
    x: float,
    y: float,
    B: float,
    dt: float,
    rng: np.random.Generator,
    env: float = 1.0,
    alpha0_x: float = 5.0,
    alpha0_y: float = 5.0,
    beta: float = 2.0,
    gamma: float = 1.0,
    sigma0: float = 0.3,
) -> tuple[float, float]:
    dx, dy = toggle_rhs(x, y, B, env, alpha0_x, alpha0_y, beta, gamma, sigma0)
    sig = noise_level(sigma0, B)
    x_new = x + dx * dt + sig * np.sqrt(dt) * rng.normal()
    y_new = y + dy * dt + sig * np.sqrt(dt) * rng.normal()
    x_new = max(x_new, 0.0)
    y_new = max(y_new, 0.0)
    return float(x_new), float(y_new)


def classify_phenotype(x: float, y: float, threshold: float = 2.5) -> int:
    if x > threshold and y < threshold:
        return 0
    if y > threshold and x < threshold:
        return 1
    return -1


def energy_cost(x: float, y: float, B: float) -> float:
    return float((x + y) * (1.0 - B + 0.1))


def generate_environment(n_steps: int, rate: float, rng: np.random.Generator) -> np.ndarray:
    """Gera sequência ambiental (0/1) com taxa de mudança."""
    env = np.zeros(n_steps, dtype=int)
    state = 0
    for t in range(n_steps):
        if rng.random() < rate:
            state = 1 - state
        env[t] = state
    # converter 0->1.0 (favoravel), 1->0.5 (desfavoravel)
    return np.where(env == 0, 1.0, 0.5)

