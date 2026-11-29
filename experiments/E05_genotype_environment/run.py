"""E05: genotipo x ambiente x energia — interacao."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np

from src.grn.comparators import run_all_comparators

LEVELS = [1.0, 0.75, 0.5, 0.3, 0.15]
GENOTYPES = ["symmetric", "asymmetric"]
ENV_RATES = ["slow", "medium", "fast"]


def main():
    all_results = []
    for B in LEVELS:
        for g in GENOTYPES:
            for e in ENV_RATES:
                res = run_all_comparators(B, n_steps=300, n_traj=5, seed0=42,
                                         genotype=g, env_rate=e)
                for r in res:
                    r["experiment"] = "E05_genotype_environment"
                    all_results.append(r)
    # Calcular interacao: diferenca de visited entre genotipos por B
    for B in LEVELS:
        for e in ENV_RATES:
            sym = [r for r in all_results if r["B"] == B and r["genotype"] == "symmetric"
                   and r["env_rate"] == e and r["comparator"] == "otra"]
            asym = [r for r in all_results if r["B"] == B and r["genotype"] == "asymmetric"
                    and r["env_rate"] == e and r["comparator"] == "otra"]
            if sym and asym:
                diff = asym[0]["visited_states_mean"] - sym[0]["visited_states_mean"]
                print(f"B={B:.2f} env={e:6s} gen_diff_visited={diff:7.2f}")

    out = Path(__file__).resolve().parents[2] / "results" / "E05_genotype_environment.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, default=str)
    print(f"\nResultados salvos em {out}")


if __name__ == "__main__":
    main()
