"""Busca A* genérica (v0.2)."""

from __future__ import annotations

import heapq
from collections.abc import Callable, Hashable, Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class SearchResult:
    path: tuple
    cost: float
    nodes_expanded: int
    found: bool


def astar(
    start: Hashable,
    goal: Hashable,
    neighbors: Callable[[Hashable], Iterable[tuple[Hashable, float]]],
    heuristic: Callable[[Hashable], float],
) -> SearchResult:
    """A* com heurística. Retorna caminho de menor custo, custo e nós expandidos."""
    open_set: list[tuple[float, int, Hashable]] = [(heuristic(start), 0, start)]
    g_score: dict[Hashable, float] = {start: 0.0}
    came_from: dict[Hashable, Hashable] = {}
    expanded = 0
    counter = 0

    while open_set:
        _, _, current = heapq.heappop(open_set)
        expanded += 1
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return SearchResult(tuple(reversed(path)), g_score[goal], expanded, True)

        for nxt, cost in neighbors(current):
            tentative = g_score[current] + cost
            if tentative < g_score.get(nxt, float("inf")):
                g_score[nxt] = tentative
                came_from[nxt] = current
                counter += 1
                heapq.heappush(open_set, (tentative + heuristic(nxt), counter, nxt))

    return SearchResult((), float("inf"), expanded, False)
