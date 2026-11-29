"""Estado bioenergético B_t (§3.2)."""

from __future__ import annotations


def compute_B(
    atp_adp: float,
    nadh_nad: float,
    delta_p: float,
    ros: float,
    damage: float,
    w: tuple[float, float, float, float, float] = (1.0, 1.0, 1.0, 1.0, 1.0),
) -> float:
    """Calcula B_t bruto (não normalizado)."""
    w1, w2, w3, w4, w5 = w
    return w1 * atp_adp + w2 * nadh_nad + w3 * delta_p - w4 * ros - w5 * damage


def normalize_B(B_raw: float, B_min: float = 0.0, B_max: float = 1.0) -> float:
    """Normaliza B_t para [0,1] por clipping (placeholder)."""
    if B_max <= B_min:
        raise ValueError("B_max must be > B_min")
    val = (B_raw - B_min) / (B_max - B_min)
    return float(min(1.0, max(0.0, val)))


def regime(B: float) -> str:
    """Classifica o regime energético (§3.2)."""
    if B > 0.7:
        return "abundante"
    if B > 0.4:
        return "intermediario"
    if B > 0.2:
        return "estresse"
    return "critico"
