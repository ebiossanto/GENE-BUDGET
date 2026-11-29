"""Tests for information metrics."""

import numpy as np

from src.statistics.information import mutual_information, regret


def test_mutual_information():
    env = np.array([0, 0, 1, 1, 0, 1])
    act = np.array([0, 0, 1, 1, 0, 1])
    mi = mutual_information(env, act)
    assert mi >= 0


def test_regret():
    assert regret(10.0, 7.0) == 3.0
    assert regret(5.0, 5.0) == 0.0
