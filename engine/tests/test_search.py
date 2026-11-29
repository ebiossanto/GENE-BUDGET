"""Tests for search (v0.2)."""

from gene_budget.search import astar, beam_search, grid_neighbors, manhattan, run_benchmark


def _grid(n=8):
    return grid_neighbors(n)


def test_astar_finds_optimal():
    n = 8
    goal = (n - 1, n - 1)
    r = astar((0, 0), goal, _grid(n), lambda node: manhattan(node, goal))
    assert r.found
    assert r.cost == 2 * (n - 1)  # caminho ótimo em grade sem obstáculos
    assert len(r.path) == r.cost + 1


def test_beam_search_finds_path():
    n = 8
    goal = (n - 1, n - 1)
    r = beam_search((0, 0), goal, _grid(n), lambda node: manhattan(node, goal), beam_width=4)
    assert r.found
    assert r.cost >= 2 * (n - 1)  # pode ser sub-ótimo, nunca menor


def test_beam_search_invalid_width():
    n = 8
    goal = (n - 1, n - 1)
    import pytest

    with pytest.raises(ValueError):
        beam_search((0, 0), goal, _grid(n), lambda node: manhattan(node, goal), beam_width=0)


def test_benchmark_h0_h1():
    r = run_benchmark(n=15, budget=0.3)
    assert r.found
    assert r.h1_nodes <= r.h0_nodes  # beam explora menos ou igual
    assert 0.0 <= r.irea <= 1.0
    assert r.regret >= 0.0


def test_benchmark_budgets_monotonic():
    # menor orçamento -> menor largura -> menos nós expandidos
    r_high = run_benchmark(n=15, budget=0.9)
    r_low = run_benchmark(n=15, budget=0.15)
    assert r_low.h1_nodes <= r_high.h1_nodes
