"""Tests for hysteresis (E06)."""

from src.grn.hysteresis import simulate_hysteresis, run_hysteresis_experiment


def test_simulate_hysteresis():
    r = simulate_hysteresis(seed=1, n_high1=50, n_low=50, n_high2=50)
    assert "hysteresis_dist" in r
    assert "state_final" in r
    assert r["hysteresis_dist"] >= 0


def test_run_hysteresis_experiment():
    res = run_hysteresis_experiment(n_seeds=3, seed0=1)
    assert len(res) == 3
    for r in res:
        assert "hysteresis" in r
        assert "hysteresis_dist" in r
