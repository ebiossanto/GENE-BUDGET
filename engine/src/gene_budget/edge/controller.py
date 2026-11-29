from __future__ import annotations

from collections.abc import Callable
from functools import wraps
from typing import Any

from ..core.models import BudgetPolicy, DecisionEvent, EffectiveProblem, Regime
from ..core.monitor import BudgetMonitor
from ..core.operator import BudgetSolver


class EdgeController:
    def __init__(self,monitor:BudgetMonitor,solver:BudgetSolver|None=None,hysteresis:float=.03):
        if not 0<=hysteresis<.2: raise ValueError("invalid hysteresis")
        self.monitor=monitor; self.solver=solver or BudgetSolver(); self.hysteresis=hysteresis; self._last:BudgetPolicy|None=None; self.events:list[DecisionEvent]=[]
    def current_policy(self)->BudgetPolicy:
        b=self.monitor.read(); candidate=self.solver.policy(b)
        if self._last and candidate.regime is not self._last.regime and abs(b-self._boundary(self._last.regime))<self.hysteresis: candidate=self.solver.policy(self._last.budget)
        _,_,event=self.solver.transform(EffectiveProblem(1,0,1),candidate.budget)
        self._last=candidate; self.events.append(event); return candidate
    def _boundary(self,r:Regime)->float:
        c=self.solver.config; return {Regime.NOMINAL:c.nominal_floor,Regime.CONSERVE:c.conserve_floor,Regime.STRESS:c.emergency_floor,Regime.EMERGENCY:c.emergency_floor}[r]
    def adapt_search(self,func:Callable[...,Any]):
        @wraps(func)
        def wrapped(*args,**kwargs):
            policy=self.current_policy(); kwargs["budget_policy"]=policy
            if policy.fallback_required and "fallback" in kwargs:
                fallback=kwargs.pop("fallback"); return fallback(*args)
            return func(*args,**kwargs)
        return wrapped
