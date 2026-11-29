"""Análise de bifurcação numérica (v0.3).

Varre um parâmetro (energia ou km) e conta o número de atratores,
detectando mudanças (bifurcações) quando o número de atratores muda.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from typing import Any

from .circuits import Circuit, ToggleSwitch
from .simulator import BioSimulator


@dataclass(frozen=True)
class BifurcationPoint:
    parameter_name: str
    value_before: float
    value_after: float
    attractors_before: int
    attractors_after: int


def analyze_bifurcation(
    circuit: Circuit | None = None,
    parameter_name: str = "energy",
    parameter_values: list[float] | None = None,
    initial_conditions: list[tuple[float, ...]] | None = None,
    t_end: float = 50.0,
    dt: float = 0.02,
    attractor_tol: float = 0.10,
) -> tuple[dict[float, int], list[BifurcationPoint]]:
    """Varre `parameter_values` e detecta bifurcações (mudança no nº de atratores).

    Para parameter_name == "energy", usa BioSimulator. Para "km", re-instancia o circuito.
    """
    circ: Any = circuit if circuit is not None else ToggleSwitch()
    if initial_conditions is None:
        initial_conditions = [(0.1, 4.0), (4.0, 0.1), (1.0, 1.0)]
    if parameter_values is None:
        parameter_values = [1.0, 0.75, 0.5, 0.3, 0.15]

    counts: dict[float, int] = {}
    for value in parameter_values:
        if parameter_name == "energy":
            sim = BioSimulator(circ, [value])
            report = sim.run_stress_sweep(
                initial_conditions, t_end=t_end, dt=dt, attractor_tol=attractor_tol
            )
            n_attr = len(report.attractors[value])
        elif parameter_name == "km":
            # Instancia circuito com km = value (assume dataclass com campo km)
            if not hasattr(circ, "km"):
                raise ValueError("circuit has no 'km' parameter")
            modified = type(circ)(**{**circ.__dict__, "km": value})
            sim = BioSimulator(modified, [0.5])
            report = sim.run_stress_sweep(
                initial_conditions, t_end=t_end, dt=dt, attractor_tol=attractor_tol
            )
            n_attr = len(report.attractors[0.5])
        else:
            raise ValueError(f"unsupported parameter_name: {parameter_name}")
        counts[value] = n_attr

    # Detecta bifurcações
    points: list[BifurcationPoint] = []
    values = sorted(counts)
    for before, after in itertools.pairwise(values):
        if counts[before] != counts[after]:
            points.append(
                BifurcationPoint(
                    parameter_name, before, after, counts[before], counts[after]
                )
            )
    return counts, points
