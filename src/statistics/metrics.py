"""Métricas principais do plano de pesquisa (§5)."""

from __future__ import annotations

import numpy as np


def irea(accessible_B: float, accessible_high: float) -> float:
    """Índice de Redução do Espaço Acessível (§5.1)."""
    if accessible_high == 0:
        raise ValueError("accessible_high must be > 0")
    return 1.0 - (accessible_B / accessible_high)


def abv_energy(atp_busca: float, atp_verificacao: float) -> float:
    """Assimetria busca–verificação (energia) (§5.2)."""
    if atp_verificacao == 0:
        raise ValueError("atp_verificacao must be > 0")
    return atp_busca / atp_verificacao


def abv_time(t_busca: float, t_verificacao: float) -> float:
    """Assimetria busca–verificação (tempo) (§5.2)."""
    if t_verificacao == 0:
        raise ValueError("t_verificacao must be > 0")
    return t_busca / t_verificacao


def regret(u_opt: float, u_chosen: float) -> float:
    """Distância do ótimo (§5.5)."""
    return u_opt - u_chosen


def resilience(lambda_adapt: float, lambda_damage: float) -> float:
    """Índice de resiliência adaptativa R* (§5.6)."""
    if lambda_damage == 0:
        raise ValueError("lambda_damage must be > 0")
    return lambda_adapt / lambda_damage


def distortion_problem(
    dS: float,
    dV: float,
    dU: float,
    deps: float,
    wS: float = 1.0,
    wV: float = 1.0,
    wU: float = 1.0,
    weps: float = 1.0,
) -> float:
    """Distorção do problema DP (§5.3)."""
    return wS * dS + wV * dV + wU * dU + weps * abs(deps)


def information_per_energy(mutual_info: float, energy_consumed: float) -> float:
    """Informação ambiental adquirida por energia IEE (§5.4)."""
    if energy_consumed == 0:
        raise ValueError("energy_consumed must be > 0")
    return mutual_info / energy_consumed
