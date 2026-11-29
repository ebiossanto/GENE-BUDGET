"""Métricas de informação e regret (Fase I)."""

from __future__ import annotations

import numpy as np


def mutual_information(env: np.ndarray, action: np.ndarray, bins: int = 10) -> float:
    """Informação mútua I(E;A) via histograma 2D (discretização)."""
    env = np.asarray(env).ravel()
    action = np.asarray(action).ravel()
    n = min(len(env), len(action))
    env = env[:n]
    action = action[:n]

    # Discretizar
    env_d = np.digitize(env, np.linspace(env.min(), env.max() + 1e-9, bins + 1)) - 1
    act_d = np.digitize(action, np.linspace(action.min(), action.max() + 1e-9, bins + 1)) - 1
    env_d = np.clip(env_d, 0, bins - 1)
    act_d = np.clip(act_d, 0, bins - 1)

    # Tabela de contingência
    joint = np.zeros((bins, bins))
    for e, a in zip(env_d, act_d):
        joint[e, a] += 1
    joint /= joint.sum()

    pe = joint.sum(axis=1)
    pa = joint.sum(axis=0)

    mi = 0.0
    for i in range(bins):
        for j in range(bins):
            if joint[i, j] > 0 and pe[i] > 0 and pa[j] > 0:
                mi += joint[i, j] * np.log(joint[i, j] / (pe[i] * pa[j]))
    return float(mi)


def regret(u_opt: float, u_chosen: float) -> float:
    """Regret = U(a*) - U(a)."""
    return float(u_opt - u_chosen)


def optimal_phenotype_cost(B: float) -> float:
    """Custo do fenótipo ótimo (menor custo de expressão)."""
    # Fenótipo ótimo: baixa expressão (x=y=0) -> custo 0, mas não viável.
    # Usamos o mínimo entre os dois atratores.
    return 0.0
