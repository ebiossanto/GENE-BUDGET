"""Análise estatística completa (§7): modelo misto, Benjamini-Hochberg, IC 95%."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.formula.api import mixedlm

from .analysis import cohens_d


def benjamini_hochberg(p_values: list[float], alpha: float = 0.05) -> list[bool]:
    """Controle de FDR via Benjamini-Hochberg. Retorna lista de rejeições."""
    p = np.asarray(p_values, dtype=float)
    n = len(p)
    order = np.argsort(p)
    ranked = p[order]
    threshold = (np.arange(1, n + 1) / n) * alpha
    below = ranked <= threshold
    # Maior índice que satisfaz
    if below.any():
        max_idx = np.where(below)[0].max()
        reject = np.zeros(n, dtype=bool)
        reject[order[:max_idx + 1]] = True
    else:
        reject = np.zeros(n, dtype=bool)
    return reject.tolist()


def confidence_interval(data: np.ndarray, confidence: float = 0.95) -> tuple[float, float]:
    """IC via t-distribution."""
    data = np.asarray(data, dtype=float)
    n = len(data)
    if n < 2:
        return (float(data.mean()), float(data.mean()))
    se = data.std(ddof=1) / np.sqrt(n)
    t = stats.t.ppf((1 + confidence) / 2, df=n - 1)
    mean = data.mean()
    return (float(mean - t * se), float(mean + t * se))


def mixed_model_analysis(df: pd.DataFrame, formula: str, groups: str) -> dict:
    """Ajusta modelo misto (MixedLM) com grupo como efeito aleatório."""
    try:
        model = mixedlm(formula, df, groups=df[groups])
        result = model.fit(reml=True)
        return {
            "converged": result.converged,
            "params": {k: float(v) for k, v in result.params.items()},
            "pvalues": {k: float(v) for k, v in result.pvalues.items()},
            "aic": float(result.aic),
            "bic": float(result.bic),
        }
    except Exception as e:
        return {"error": str(e)}


def full_analysis(results_path: str) -> dict:
    """Análise completa dos resultados da Fase I."""
    with open(results_path, encoding="utf-8") as f:
        results = json.load(f)

    df = pd.DataFrame(results)

    # 1. ANOVA por métrica
    metrics = ["visited_states_mean", "total_cost_mean", "mutual_info_mean", "regret_mean"]
    anova_results = {}
    for m in metrics:
        groups = [g[m].values for _, g in df.groupby("comparator")]
        if len(groups) >= 2 and all(len(g) > 1 for g in groups):
            f, p = stats.f_oneway(*groups)
        else:
            f, p = float("nan"), float("nan")
        anova_results[m] = {"F": float(f), "p": float(p)}

    # 2. Benjamini-Hochberg sobre p-values das métricas
    pvals = [anova_results[m]["p"] for m in metrics]
    bh_reject = benjamini_hochberg(pvals, alpha=0.05)

    # 3. Cohen's d e IC 95% para cada comparador vs otra
    comparisons = {}
    if "otra" in df["comparator"].values:
        otra_vals = df[df["comparator"] == "otra"]
        for comp in df["comparator"].unique():
            if comp == "otra":
                continue
            comp_vals = df[df["comparator"] == comp]
            d = {}
            ci = {}
            for m in metrics:
                vals_c = comp_vals[m].values
                vals_o = otra_vals[m].values
                d[m] = cohens_d(vals_c, vals_o)
                ci[m] = confidence_interval(vals_c - vals_o.mean() if len(vals_c) == len(vals_o) else vals_c)
            comparisons[comp] = {"cohens_d": d, "ci_95": ci}

    # 4. Modelo misto (se houver colunas de fatores)
    mixed = None
    if "B" in df.columns and "genotype" in df.columns:
        # Criar variável de grupo
        df["group"] = df["comparator"].astype(str) + "_" + df["genotype"].astype(str)
        try:
            mixed = mixed_model_analysis(df, "visited_states_mean ~ C(comparator) + B", "group")
        except Exception as e:
            mixed = {"error": str(e)}

    return {
        "anova": anova_results,
        "benjamini_hochberg_reject": dict(zip(metrics, bh_reject)),
        "comparisons_vs_otra": comparisons,
        "mixed_model": mixed,
        "n_observations": len(df),
        "n_comparators": df["comparator"].nunique(),
    }
