"""Adaptador MUTARIC: S*, tensão, resíduo, limiar tau, homeostase (§1.2)."""

from __future__ import annotations

import numpy as np


def optimal_state(observed: np.ndarray, target: np.ndarray) -> np.ndarray:
    """Estado ótimo S* (placeholder: média móvel)."""
    observed = np.asarray(observed, dtype=float)
    target = np.asarray(target, dtype=float)
    return (observed + target) / 2.0


def tension(state: np.ndarray, target: np.ndarray) -> float:
    """Tensão causada pela distância ao alvo (norma L2)."""
    return float(np.linalg.norm(np.asarray(state) - np.asarray(target)))


def adaptive_threshold(base: float, exhaustion: float, alpha: float = 1.0) -> float:
    """Limiar adaptativo tau (§1.2: aumento de 0.7->0.9 reduz ~60% relações novas)."""
    return base + alpha * exhaustion


def residue(energy_budget: float, observed_cost: float) -> float:
    """Resíduo operacional (sem alegar equivalência termodinâmica)."""
    return float(energy_budget - observed_cost)
