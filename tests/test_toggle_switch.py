"""Tests for toggle switch (Fase I)."""

import numpy as np

from src.grn.toggle_switch import (
    toggle_rhs, euler_step, classify_phenotype, production_rate, noise_level,
)
from src.grn.simulation import simulate_trajectory
from src.grn.comparators import COMPARATORS, run_all_comparators


def test_toggle_rhs():
    dx, dy = toggle_rhs(1.0, 1.0, B=1.0)
    assert np.isfinite(dx) and np.isfinite(dy)


def test_euler_step():
    rng = np.random.default_rng(0)
    x, y = euler_step(1.0, 1.0, B=0.5, dt=0.1, rng=rng)
    assert x >= 0 and y >= 0
    assert np.isfinite(x) and np.isfinite(y)


def test_classify_phenotype():
    assert classify_phenotype(5.0, 1.0) == 0
    assert classify_phenotype(1.0, 5.0) == 1
    assert classify_phenotype(1.0, 1.0) == -1


def test_production_rate():
    assert production_rate(5.0, 1.0) == 5.0
    assert production_rate(5.0, 0.5) == 2.5


def test_noise_level():
    assert noise_level(0.3, 1.0) < noise_level(0.3, 0.3)


def test_simulate_trajectory():
    t = simulate_trajectory(B=0.5, n_steps=100, seed=1)
    assert t["x"].shape == (100,)
    assert t["visited_states"] > 0
    assert t["n_attractors"] >= 0


def test_comparators_exist():
    assert len(COMPARATORS) == 7
    assert set(COMPARATORS.keys()) == {"fixed", "otra", "no_memory", "mutaric_threshold",
                                       "exhaustive", "random", "optimal"}


def test_run_all_comparators():
    res = run_all_comparators(0.5, n_steps=50, n_traj=3, seed0=1)
    assert len(res) == 7
    for r in res:
        assert "visited_states_mean" in r
        assert "comparator" in r
