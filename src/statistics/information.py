"""Métricas de informação e regret (Fase I)."""

from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree
from scipy.special import digamma


def mutual_information(env: np.ndarray, action: np.ndarray, bins: int = 10) -> float:
    """Informação mútua I(E;A) via histograma 2D (discretização)."""
    env = np.asarray(env).ravel()
    action = np.asarray(action).ravel()
    n = min(len(env), len(action))
    env = env[:n]
    action = action[:n]

    env_d = np.digitize(env, np.linspace(env.min(), env.max() + 1e-9, bins + 1)) - 1
    act_d = np.digitize(action, np.linspace(action.min(), action.max() + 1e-9, bins + 1)) - 1
    env_d = np.clip(env_d, 0, bins - 1)
    act_d = np.clip(act_d, 0, bins - 1)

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


def mutual_information_knn(env: np.ndarray, action: np.ndarray, k: int = 5) -> float:
    """Estimador k-NN de informação mútua (Kraskov-Stögbauer-Grassberger).

    Mais robusto que a discretização por histograma, especialmente para
    variáveis contínuas. Usa distâncias no espaço conjunto e marginais.
    """
    env = np.asarray(env, dtype=float).ravel()
    action = np.asarray(action, dtype=float).ravel()
    n = min(len(env), len(action))
    env = env[:n]
    action = action[:n]

    if n < k + 1:
        return 0.0

    # Espaço conjunto (2D)
    data = np.column_stack([env, action])
    # Normalizar
    for col in range(data.shape[1]):
        rng = data[:, col].max() - data[:, col].min()
        if rng > 0:
            data[:, col] = (data[:, col] - data[:, col].min()) / rng

    tree_joint = cKDTree(data)
    # Distância ao k-ésimo vizinho em espaço conjunto
    dists, _ = tree_joint.query(data, k=k + 1)
    eps = dists[:, -1]  # distância ao k-ésimo vizinho

    # Contar vizinhos dentro de eps em cada marginal
    tree_env = cKDTree(data[:, 0:1])
    tree_act = cKDTree(data[:, 1:2])

    nx = np.array([len(tree_env.query_ball_point(data[i, 0:1], eps[i] - 1e-12)) - 1
                   for i in range(n)])
    ny = np.array([len(tree_act.query_ball_point(data[i, 1:2], eps[i] - 1e-12)) - 1
                   for i in range(n)])

    nx = np.clip(nx, 1, None)
    ny = np.clip(ny, 1, None)

    mi = digamma(k) - np.mean(digamma(nx + 1) + digamma(ny + 1)) + digamma(n)
    return float(max(mi, 0.0))


def regret(u_opt: float, u_chosen: float) -> float:
    return float(u_opt - u_chosen)


def optimal_phenotype_cost(B: float) -> float:
    return 0.0
