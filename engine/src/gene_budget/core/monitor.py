from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class BudgetMonitor(Protocol):
    def read(self) -> float: ...
@dataclass
class SyntheticBattery:
    level: float=1.0; drain_per_read: float=0.0
    def read(self)->float:
        current=max(0.0,min(1.0,self.level)); self.level=max(0.0,self.level-self.drain_per_read); return current
@dataclass
class ComputeQuota:
    remaining: int; total: int
    def read(self)->float:
        if self.total <= 0 or self.remaining < 0: raise ValueError("invalid quota")
        return min(1.0,self.remaining/self.total)
    def consume(self, units:int)->None:
        if units<0: raise ValueError("units must be nonnegative")
        self.remaining=max(0,self.remaining-units)
