"""E03: deslocamento de limiar sensorial — theta(B) e fracao de respostas."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np

from src.grn.toggle_switch import classify_phenotype
from src.grn.simulation import simulate_trajectory

LEVELS = [1.0, 0.75, 0.5, 0.3, 0.15]
THETA0 = 2.5
ALPHA = 2.0


def theta(B):
    return THETA0 + ALPHA * (1 - B)


def main():
    all_results = []
    for B in LEVELS:
        th = theta(B)
        # Simular e contar frac de respostas (fenotipo != -1) para varios thresholds
        fracs = []
        for seed in range(10):
            t = simulate_trajectory(B=B, n_steps=500, seed=seed, threshold=th)
            frac = float(np.mean(t["phenotypes"] >= 0))
            fracs.append(frac)
        res = {
            "experiment": "E03_threshold",
            "B": B,
            "theta": th,
            "frac_response_mean": float(np.mean(fracs)),
            "frac_response_std": float(np.std(fracs)),
        }
        all_results.append(res)
        print(f"B={B:.2f} theta={th:.3f} frac_response={res['frac_response_mean']:.3f}")

    out = Path(__file__).resolve().parents[2] / "results" / "E03_threshold.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, default=str)
    print(f"\nResultados salvos em {out}")


if __name__ == "__main__":
    main()
