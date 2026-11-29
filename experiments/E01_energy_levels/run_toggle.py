"""E01: toggle switch de 2 genes — 5 niveis x 7 comparadores x genotipos x ambientes."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.grn.comparators import run_all_comparators

LEVELS = [1.0, 0.75, 0.5, 0.3, 0.15]
GENOTYPES = ["symmetric", "asymmetric"]
ENV_RATES = ["slow", "medium", "fast"]


def main():
    all_results = []
    for B in LEVELS:
        for g in GENOTYPES:
            for e in ENV_RATES:
                print(f"\n=== B={B:.2f} gen={g} env={e} ===")
                res = run_all_comparators(B, n_steps=300, n_traj=5, seed0=42,
                                         genotype=g, env_rate=e)
                for r in res:
                    print(f"  {r['comparator']:20s} visited={r['visited_states_mean']:7.1f} "
                          f"MI={r['mutual_info_mean']:.4f} regret={r['regret_mean']:.4f} "
                          f"cost={r['total_cost_mean']:8.1f}")
                all_results.extend(res)

    out = Path(__file__).resolve().parents[2] / "results" / "E01_toggle_switch_full.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, default=str)
    print(f"\nResultados salvos em {out}")


if __name__ == "__main__":
    main()
