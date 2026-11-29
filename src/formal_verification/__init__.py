"""Verificação formal de lemas via Z3 SMT."""

from .lemmas import (
    Z3_AVAILABLE,
    run_all_lemmas,
    verify_irea_bounds,
    verify_irea_monotonicity,
    verify_regret_nonneg,
    verify_resilience_positivity,
    verify_threshold_range,
    verify_abv_positivity,
)

__all__ = [
    "Z3_AVAILABLE",
    "run_all_lemmas",
    "verify_irea_bounds",
    "verify_irea_monotonicity",
    "verify_regret_nonneg",
    "verify_resilience_positivity",
    "verify_threshold_range",
    "verify_abv_positivity",
]
