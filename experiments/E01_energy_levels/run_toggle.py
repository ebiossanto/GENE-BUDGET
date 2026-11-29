"""E01: toggle switch de 2 genes — 5 niveis de energia x 7 comparadores."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np

from src.grn.comparators import run_all_comparators

LEVELS = [1.0, 0.75, 0.5, 0.3, 0.15]


def main():
    all_results = []
    for B in LEVELS:
        print(f"\n=== B = {B:.2f} ===")
        res = run_all_comparators(B, n_steps=500, n_traj=10, seed0=42)
        for r in res:
            print(f"  {r['comparator']:20s} visited={r['visited_states_mean']:8.1f} "
                  f"attractors={r['n_attractors_mean']:.2f} cost={r['total_cost_mean']:10.1f}")
        all_results.extend(res)

    out = Path(__file__).resolve().parents[2] / "results" / "E01_toggle_switch.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, default=str)
    print(f"\nResultados salvos em {out}")


if __name__ == "__main__":
    main()
