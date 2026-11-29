"""E02: poda do espaço de busca — |S_acessivel| vs B."""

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
                    # IREA aproximado: 1 - visited(B)/visited(1.0)
                    # (calculado post-hoc; aqui armazenamos visited)
                    r["experiment"] = "E02_pruning"
                    all_results.append(r)
                    print(f"B={B:.2f} {g:12s} {e:6s} {r['comparator']:20s} "
                          f"visited={r['visited_states_mean']:7.1f}")

    out = Path(__file__).resolve().parents[2] / "results" / "E02_pruning.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, default=str)
    print(f"\nResultados salvos em {out}")


if __name__ == "__main__":
    main()
