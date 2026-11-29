"""Tests for full statistical analysis."""

import numpy as np

from src.statistics.full_analysis import benjamini_hochberg, confidence_interval


def test_benjamini_hochberg():
    pvals = [0.001, 0.01, 0.04, 0.5, 0.9]
    rej = benjamini_hochberg(pvals, alpha=0.05)
    assert rej[0] is True
    assert rej[-1] is False


def test_confidence_interval():
    data = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    lo, hi = confidence_interval(data)
    assert lo < hi
    assert lo <= data.mean() <= hi


def test_benjamini_hochberg_all_reject():
    pvals = [0.001, 0.002, 0.003]
    rej = benjamini_hochberg(pvals, alpha=0.05)
    assert all(rej)
