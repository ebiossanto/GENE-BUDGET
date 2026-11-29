"""Testes adicionais para cobertura de casos de erro e caminhos Z3."""

import pytest

from gene_budget import BudgetSolver, EffectiveProblem
from gene_budget.core.metrics import (
    energy_efficiency,
    irea,
    regret,
    search_verification_asymmetry,
    shannon_entropy,
)
from gene_budget.formal import (
    make_certificate,
    prove_linear_threshold_bounds,
    verify_monotonicity_grid,
    verify_policy_invariants,
)


def test_metrics_error_paths():
    with pytest.raises(ValueError):
        irea(0, 10)
    with pytest.raises(ValueError):
        irea(10, 11)
    assert irea(10, 0) == 1.0
    with pytest.raises(ValueError):
        energy_efficiency(1.0, 0.0)
    with pytest.raises(ValueError):
        search_verification_asymmetry(-1.0, 1.0)
    with pytest.raises(ValueError):
        search_verification_asymmetry(1.0, 0.0)
    with pytest.raises(ValueError):
        shannon_entropy([0, 1], base=1.0)


def test_metrics_edges():
    assert regret(1.0, 2.0) == 0.0  # clamp em zero
    assert shannon_entropy([]) == 0.0
    assert shannon_entropy([0, 0]) == 0.0


def test_formal_z3_threshold():
    r = prove_linear_threshold_bounds()
    assert r.verified is True


def test_formal_invariants_and_certificate():
    p = BudgetSolver().policy(0.1)
    assert verify_policy_invariants(p).verified
    cert = make_certificate(verify_monotonicity_grid(steps=10), {"run": "test"})
    assert len(cert["sha256"]) == 64


def test_transform_error():
    with pytest.raises(ValueError):
        EffectiveProblem(0, 0.01, 10)
    with pytest.raises(ValueError):
        EffectiveProblem(10, 1.5, 10)
    with pytest.raises(ValueError):
        EffectiveProblem(10, 0.01, 0)
