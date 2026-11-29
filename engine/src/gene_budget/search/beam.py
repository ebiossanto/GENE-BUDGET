"""Beam search com largura limitada (v0.2)."""

from __future__ import annotations

from collections.abc import Callable, Hashable, Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class BeamResult:
    path: tuple
    cost: float
    nodes_expanded: int
    found: bool


def beam_search(
    start: Hashable,
    goal: Hashable,
    neighbors: Callable[[Hashable], Iterable[tuple[Hashable, float]]],
    heuristic: Callable[[Hashable], float],
    beam_width: int,
) -> BeamResult:
    """Beam search determinístico: mantém os `beam_width` melhores candidatos por camada.

    `nodes_expanded` conta nós DISTINTOS visitados (espaço de busca acessível).
    """
    if beam_width < 1:
        raise ValueError("beam_width must be >= 1")

    frontier: list[tuple[float, int, tuple[Hashable, ...], float]] = [
        (heuristic(start), 0, (start,), 0.0)
    ]
    visited: set[Hashable] = {start}

    while frontier:
        for _, _, path, cost in frontier:
            if path[-1] == goal:
                return BeamResult(path, cost, len(visited), True)

        candidates: list[tuple[float, int, tuple[Hashable, ...], float]] = []
        for _, _, path, cost in frontier:
            for nxt, step_cost in neighbors(path[-1]):
                if nxt in path:
                    continue
                new_path = path + (nxt,)
                new_cost = cost + step_cost
                priority = new_cost + heuristic(nxt)
                candidates.append((priority, len(visited), new_path, new_cost))

        if not candidates:
            return BeamResult((), float("inf"), len(visited), False)

        candidates.sort(key=lambda x: x[0])
        frontier = candidates[:beam_width]
        for _, _, path, _ in frontier:
            visited.add(path[-1])

    return BeamResult((), float("inf"), len(visited), False)
