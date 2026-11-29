from __future__ import annotations

from dataclasses import dataclass

from .models import BudgetPolicy, DecisionEvent, EffectiveProblem, ReasonCode, Regime


def _clamp(x: float, lo: float, hi: float) -> float: return max(lo, min(hi, x))

@dataclass(frozen=True)
class PolicyConfig:
    nominal_floor: float=0.75; conserve_floor: float=0.45; emergency_floor: float=0.20
    max_prune: float=0.90; prune_shape: float=1.5; tau_nominal: float=0.80; tau_gain: float=0.15
    base_branches: int=64; base_memory: int=100; max_compression: int=8
    def __post_init__(self):
        if not 0 < self.emergency_floor < self.conserve_floor < self.nominal_floor < 1: raise ValueError("regime floors must be ordered")
        if not 0 <= self.max_prune < 1 or self.prune_shape <= 0: raise ValueError("invalid pruning config")

class BudgetSolver:
    def __init__(self, config: PolicyConfig|None=None): self.config=config or PolicyConfig()
    def policy(self, budget: float) -> BudgetPolicy:
        if not 0 <= budget <= 1: raise ValueError("budget must be in [0,1]")
        c=self.config
        if budget>=c.nominal_floor: regime=Regime.NOMINAL
        elif budget>=c.conserve_floor: regime=Regime.CONSERVE
        elif budget>=c.emergency_floor: regime=Regime.STRESS
        else: regime=Regime.EMERGENCY
        prune=_clamp((1-budget)**c.prune_shape,0,c.max_prune)
        branches=max(1, round(c.base_branches*(1-prune)))
        compression=max(1, round(1+(1-budget)*(c.max_compression-1)))
        memory=max(0, round(c.base_memory*budget))
        tau=_clamp(c.tau_nominal+c.tau_gain*(1-budget),0,1)
        return BudgetPolicy(budget,regime,prune,tau,compression,memory,branches,regime is Regime.EMERGENCY,regime is Regime.EMERGENCY)
    def transform(self, problem: EffectiveProblem, budget: float):
        p=self.policy(budget)
        new_count=max(1, round(problem.state_count*(1-p.prune_ratio)/p.compression_level))
        transformed=EffectiveProblem(new_count,min(1.0,problem.error_tolerance+(1-budget)*0.20),max(1e-9,problem.time_horizon*max(budget,0.10)),problem.resolution/p.compression_level,{**problem.metadata,"source_state_count":problem.state_count})
        reason={Regime.NOMINAL:ReasonCode.NOMINAL_BUDGET,Regime.CONSERVE:ReasonCode.BUDGET_CONSERVATION,Regime.STRESS:ReasonCode.ENERGY_STRESS,Regime.EMERGENCY:ReasonCode.EMERGENCY_FALLBACK}[p.regime]
        return p,transformed,DecisionEvent(reason,budget,p)
