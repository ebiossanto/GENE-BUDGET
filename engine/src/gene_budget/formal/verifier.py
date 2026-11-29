from __future__ import annotations

import itertools
from dataclasses import dataclass

from ..core.models import BudgetPolicy, Regime
from ..core.operator import BudgetSolver


@dataclass(frozen=True)
class VerificationResult:
    verified:bool; property_name:str; detail:str; counterexample:dict|None=None
def verify_policy_invariants(p:BudgetPolicy)->VerificationResult:
    ok=0<=p.budget<=1 and 0<=p.prune_ratio<1 and p.max_branches>=1 and p.compression_level>=1
    if p.regime is Regime.EMERGENCY: ok=ok and p.allow_abandon and p.fallback_required
    return VerificationResult(ok,"policy_invariants","all concrete invariants hold" if ok else "invariant violation",None if ok else {"budget":p.budget})
def verify_monotonicity_grid(solver:BudgetSolver|None=None,steps:int=1000)->VerificationResult:
    if steps<2: raise ValueError("steps must be >=2")
    s=solver or BudgetSolver(); ps=[s.policy(i/steps) for i in range(steps+1)]
    for low,high in itertools.pairwise(ps):
        if low.max_branches>high.max_branches or low.memory_horizon>high.memory_horizon or low.compression_level<high.compression_level:
            return VerificationResult(False,"grid_monotonicity","counterexample found",{"low":low.budget,"high":high.budget})
    return VerificationResult(True,"grid_monotonicity",f"verified on {steps+1} grid points")
def prove_linear_threshold_bounds(tau_nominal=.8,tau_gain=.15)->VerificationResult:
    try:
        from z3 import Or, Real, Solver, sat
    except ImportError:
        return VerificationResult(False,"z3_threshold_bounds","z3-solver not installed")
    b=Real('b'); tau=tau_nominal+tau_gain*(1-b); q=Solver(); q.add(b>=0,b<=1,Or(tau<0,tau>1))
    if q.check()==sat:return VerificationResult(False,"z3_threshold_bounds","counterexample",{"model":str(q.model())})
    return VerificationResult(True,"z3_threshold_bounds","proved for all real B in [0,1]")
