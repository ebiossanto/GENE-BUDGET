"""Análise estatística da Fase I (§7)."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy import stats


def cohens_d(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    pooled = np.sqrt((a.std(ddof=1) ** 2 + b.std(ddof=1) ** 2) / 2)
    if pooled == 0:
        return 0.0
    return float((a.mean() - b.mean()) / pooled)


def compare_comparators(results: list[dict], metric: str = "visited_states_mean") -> dict:
    """Compara comparadores via ANOVA one-way e Cohen's d vs 'otra'."""
    groups = {}
    for r in results:
        groups.setdefault(r["comparator"], []).append(r[metric])

    # ANOVA
    arrays = [np.array(v) for v in groups.values()]
    if len(arrays) >= 2 and all(len(a) > 1 for a in arrays):
        f, p = stats.f_oneway(*arrays)
    else:
        f, p = float("nan"), float("nan")

    # Cohen's d vs otra
    d_vs_otra = {}
    if "otra" in groups:
        for name, vals in groups.items():
            if name != "otra":
                d_vs_otra[name] = cohens_d(vals, groups["otra"])

    return {
        "metric": metric,
        "anova_F": float(f),
        "anova_p": float(p),
        "cohens_d_vs_otra": d_vs_otra,
        "group_means": {k: float(np.mean(v)) for k, v in groups.items()},
        "group_stds": {k: float(np.std(v, ddof=1)) for k, v in groups.items()},
    }


def analyze_by_energy(results: list[dict]) -> dict:
    """Analisa por nível de energia."""
    by_B = {}
    for r in results:
        by_B.setdefault(r["B"], []).append(r)
    out = {}
    for B, res in by_B.items():
        out[str(B)] = compare_comparators(res, "visited_states_mean")
    return out


def run_analysis(results_path: str) -> dict:
    with open(results_path, encoding="utf-8") as f:
        results = json.load(f)
    return {
        "by_energy_visited": analyze_by_energy(results),
        "overall_visited": compare_comparators(results, "visited_states_mean"),
        "overall_cost": compare_comparators(results, "total_cost_mean"),
        "overall_mi": compare_comparators(results, "mutual_info_mean"),
        "overall_regret": compare_comparators(results, "regret_mean"),
    }
