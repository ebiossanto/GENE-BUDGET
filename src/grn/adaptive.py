"""Lei de adaptação de redes regulatórias (§3.3).

tau_g * dg_ij/dt = g_ij * [dx_ij^2 - c_ij(B) - k * g_ij^(gamma-1)]
c_ij(B) = c0_ij + alpha*(1 - B)
"""
from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def adaptation_rhs(
    t: float,
    g: np.ndarray,
    dx: np.ndarray,
    c0: np.ndarray,
    B: float,
    alpha: float,
    k: float,
    gamma: float,
    tau_g: float,
) -> np.ndarray:
    g = np.asarray(g, dtype=float)
    dx = np.asarray(dx, dtype=float)
    c0 = np.asarray(c0, dtype=float)
    c = c0 + alpha * (1.0 - B)
    dg = g * (dx**2 - c - k * g ** (gamma - 1.0)) / tau_g
    return dg


def integrate_adaptation(
    g0: np.ndarray,
    dx: np.ndarray,
    c0: np.ndarray,
    B: float,
    alpha: float = 1.0,
    k: float = 1.0,
    gamma: float = 2.0,
    tau_g: float = 1.0,
    t_span: tuple[float, float] = (0.0, 10.0),
    method: str = "RK45",
) -> object:
    """Integra a lei de adaptação para um B constante."""
    g0 = np.asarray(g0, dtype=float).ravel()
    dx = np.asarray(dx, dtype=float).ravel()
    c0 = np.asarray(c0, dtype=float).ravel()

    def rhs(t, y):
        return adaptation_rhs(t, y, dx, c0, B, alpha, k, gamma, tau_g)

    return solve_ivp(rhs, t_span, g0, method=method, dense_output=True)
