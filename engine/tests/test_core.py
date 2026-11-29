import pytest

from gene_budget import BudgetSolver, EffectiveProblem, Regime
from gene_budget.core.metrics import irea, shannon_entropy
from gene_budget.formal import verify_monotonicity_grid, verify_policy_invariants


def test_regimes_and_emergency():
    s=BudgetSolver(); assert s.policy(.9).regime is Regime.NOMINAL
    p=s.policy(.1); assert p.regime is Regime.EMERGENCY and p.fallback_required

def test_transform_reduces_problem():
    _,out,_=BudgetSolver().transform(EffectiveProblem(1000,.01,10),.3)
    assert out.state_count<1000 and out.error_tolerance>.01 and out.time_horizon<10

def test_invalid_budget():
    with pytest.raises(ValueError): BudgetSolver().policy(1.1)

def test_metrics():
    assert irea(100,25)==.75; assert shannon_entropy([0,1])==1

def test_formal_grid():
    assert verify_monotonicity_grid(steps=100).verified
    assert verify_policy_invariants(BudgetSolver().policy(.1)).verified
