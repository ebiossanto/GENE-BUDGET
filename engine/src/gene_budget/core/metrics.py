from __future__ import annotations

import math
from collections import Counter
from collections.abc import Hashable, Iterable


def irea(reference_states: int, accessible_states: int) -> float:
    if reference_states < 1 or not 0 <= accessible_states <= reference_states: raise ValueError("invalid state counts")
    return 1-accessible_states/reference_states

def regret(optimal_utility: float, achieved_utility: float) -> float: return max(0.0, optimal_utility-achieved_utility)
def energy_efficiency(utility: float, energy: float) -> float:
    if energy <= 0: raise ValueError("energy must be positive")
    return utility/energy

def search_verification_asymmetry(search_cost: float, verification_cost: float) -> float:
    if search_cost < 0 or verification_cost <= 0: raise ValueError("invalid costs")
    return search_cost/verification_cost

def shannon_entropy(states: Iterable[Hashable], base: float=2.0) -> float:
    values=list(states)
    if not values: return 0.0
    if base <= 0 or base == 1: raise ValueError("invalid logarithm base")
    counts=Counter(values); n=len(values)
    return -sum((v/n)*math.log(v/n,base) for v in counts.values())
