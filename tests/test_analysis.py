"""Tests for Phase I analysis."""

import numpy as np
from src.statistics.analysis import cohens_d, compare_comparators


def test_cohens_d():
    a = np.array([1.0, 2.0, 3.0])
    b = np.array([4.0, 5.0, 6.0])
    d = cohens_d(a, b)
    assert d < 0


def test_compare_comparators():
    results = [
        {"comparator": "a", "visited_states_mean": 10.0, "total_cost_mean": 5.0,
         "mutual_info_mean": 0.1, "regret_mean": 0.0},
        {"comparator": "a", "visited_states_mean": 12.0, "total_cost_mean": 6.0,
         "mutual_info_mean": 0.2, "regret_mean": 0.1},
        {"comparator": "b", "visited_states_mean": 20.0, "total_cost_mean": 8.0,
         "mutual_info_mean": 0.0, "regret_mean": 0.5},
        {"comparator": "b", "visited_states_mean": 22.0, "total_cost_mean": 9.0,
         "mutual_info_mean": 0.0, "regret_mean": 0.6},
    ]
    r = compare_comparators(results, "visited_states_mean")
    assert "anova_F" in r
    assert "group_means" in r
    assert "a" in r["group_means"]
