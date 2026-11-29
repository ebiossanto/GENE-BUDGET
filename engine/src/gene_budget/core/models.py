from __future__ import annotations

import json
import time
from collections.abc import Mapping
from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class Regime(str, Enum):
    NOMINAL="nominal"; CONSERVE="conserve"; STRESS="stress"; EMERGENCY="emergency"
class ReasonCode(str, Enum):
    NOMINAL_BUDGET="nominal_budget"; BUDGET_CONSERVATION="budget_conservation"; ENERGY_STRESS="energy_stress"; EMERGENCY_FALLBACK="emergency_fallback"

@dataclass(frozen=True)
class EffectiveProblem:
    state_count: int
    error_tolerance: float
    time_horizon: float
    resolution: float = 1.0
    metadata: Mapping[str, Any] = field(default_factory=dict, compare=False)
    def __post_init__(self):
        if self.state_count < 1: raise ValueError("state_count must be >= 1")
        if not 0 <= self.error_tolerance <= 1: raise ValueError("error_tolerance must be in [0,1]")
        if self.time_horizon <= 0 or not 0 < self.resolution <= 1: raise ValueError("invalid horizon/resolution")

@dataclass(frozen=True)
class BudgetPolicy:
    budget: float; regime: Regime; prune_ratio: float; confidence_tau: float
    compression_level: int; memory_horizon: int; max_branches: int
    allow_abandon: bool; fallback_required: bool
    def __post_init__(self):
        if not 0 <= self.budget <= 1: raise ValueError("budget must be in [0,1]")
        if not 0 <= self.prune_ratio < 1: raise ValueError("prune_ratio must be in [0,1)")
        if not 0 <= self.confidence_tau <= 1: raise ValueError("confidence_tau must be in [0,1]")
        if self.compression_level < 1 or self.memory_horizon < 0 or self.max_branches < 1: raise ValueError("invalid discrete policy field")

@dataclass(frozen=True)
class DecisionEvent:
    reason: ReasonCode; budget: float; policy: BudgetPolicy; timestamp_ns: int = field(default_factory=time.time_ns)
    def to_json(self) -> str:
        d=asdict(self); d["reason"]=self.reason.value; d["policy"]["regime"]=self.policy.regime.value
        return json.dumps(d, sort_keys=True, separators=(",", ":"))
