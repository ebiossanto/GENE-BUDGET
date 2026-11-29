"""Tests for core modules."""

import numpy as np

from src.metabolism.bioenergy import compute_B, normalize_B, regime
from src.statistics.metrics import irea, abv_energy, regret, resilience
from src.mutaric_adapter.core import tension, adaptive_threshold, residue
from src.grn.adaptive import adaptation_rhs


def test_bioenergy():
    B = compute_B(2.0, 1.0, 0.5, 0.1, 0.05)
    assert B > 0
    bn = normalize_B(B, B_min=0, B_max=5)
    assert 0 <= bn <= 1
    assert regime(0.8) == "abundante"
    assert regime(0.1) == "critico"


def test_metrics():
    assert irea(5, 10) == 0.5
    assert abv_energy(4, 2) == 2.0
    assert regret(10, 7) == 3
    assert resilience(2, 1) == 2.0


def test_mutaric():
    t = tension([1.0, 2.0], [0.0, 0.0])
    assert t > 0
    assert abs(adaptive_threshold(0.7, 0.2) - 0.9) < 1e-9
    assert residue(1.0, 0.4) == 0.6


def test_adaptation_rhs():
    g = np.array([0.5, 0.3])
    dx = np.array([1.0, 0.5])
    c0 = np.array([0.1, 0.1])
    dg = adaptation_rhs(0, g, dx, c0, B=0.5, alpha=1.0, k=1.0, gamma=2.0, tau_g=1.0)
    assert dg.shape == g.shape
