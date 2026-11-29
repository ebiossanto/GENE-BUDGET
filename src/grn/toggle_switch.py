"""Toggle switch de 2 genes acoplado à energia (Fase I).

Modelo clássico de Gardner et al. (2000), estendido com orçamento energético B.

Dinâmica:
    dx/dt = alpha_x(B)/(1 + y^beta) - gamma*x + sigma(B)*xi_x
    dy/dt = alpha_y(B)/(1 + x^beta) - gamma*y + sigma(B)*xi_y

onde:
    alpha_i(B) = alpha0_i * B          (produção escala com energia)
    sigma(B)   = sigma0*(1-B+eps)      (ruído maior com menos energia)
    gamma      = taxa de degradação (constante)

Estados fenotípicos:
    A: x alto, y baixo
    B: x baixo, y alto
"""

from __future__ import annotations

import numpy as np


def production_rate(alpha0: float, B: float) -> float:
    """Taxa de produção acoplada à energia."""
    return float(alpha0 * max(B, 1e-6))


def noise_level(sigma0: float, B: float, eps: float = 0.05) -> float:
    """Nível de ruído (maior com menos energia)."""
    return float(sigma0 * (1.0 - B + eps))


def toggle_rhs(
    x: float,
    y: float,
    B: float,
    alpha0_x: float = 5.0,
    alpha0_y: float = 5.0,
    beta: float = 2.0,
    gamma: float = 1.0,
    sigma0: float = 0.3,
) -> tuple[float, float]:
    """Derivadas determinísticas (sem ruído)."""
    ax = production_rate(alpha0_x, B)
    ay = production_rate(alpha0_y, B)
    dx = ax / (1.0 + y ** beta) - gamma * x
    dy = ay / (1.0 + x ** beta) - gamma * y
    return dx, dy


def euler_step(
    x: float,
    y: float,
    B: float,
    dt: float,
    rng: np.random.Generator,
    alpha0_x: float = 5.0,
    alpha0_y: float = 5.0,
    beta: float = 2.0,
    gamma: float = 1.0,
    sigma0: float = 0.3,
) -> tuple[float, float]:
    """Um passo de Euler-Maruyama."""
    dx, dy = toggle_rhs(x, y, B, alpha0_x, alpha0_y, beta, gamma, sigma0)
    sig = noise_level(sigma0, B)
    x_new = x + dx * dt + sig * np.sqrt(dt) * rng.normal()
    y_new = y + dy * dt + sig * np.sqrt(dt) * rng.normal()
    x_new = max(x_new, 0.0)
    y_new = max(y_new, 0.0)
    return float(x_new), float(y_new)


def classify_phenotype(x: float, y: float, threshold: float = 2.5) -> int:
    """Classifica fenótipo: 0 = A (x alto, y baixo), 1 = B (x baixo, y alto), -1 = indeterminado."""
    if x > threshold and y < threshold:
        return 0
    if y > threshold and x < threshold:
        return 1
    return -1


def energy_cost(x: float, y: float, B: float) -> float:
    """Custo energético instantâneo (produção + manutenção)."""
    return float((x + y) * (1.0 - B + 0.1))
