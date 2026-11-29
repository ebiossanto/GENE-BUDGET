"""Experimento em escala (para HPC). Configurável via argumentos."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.grn.comparators import run_all_comparators

LEVELS = [1.0, 0.75, 0.5, 0.3, 0.15]
GENOTYPES = ["symmetric", "asymmetric"]
ENV_RATES = ["slow", "medium", "fast"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-traj", type=int, default=100)
    parser.add_argument("--n-seeds", type=int, default=10)
    parser.add_argument("--n-steps", type=int, default=500)
    parser.add_argument("--output", default="results/E01_scale.json")
    args = parser.parse_args()

    all_results = []
    total = len(LEVELS) * len(GENOTYPES) * len(ENV_RATES)
    done = 0
    for B in LEVELS:
        for g in GENOTYPES:
            for e in ENV_RATES:
                done += 1
                print(f"[{done}/{total}] B={B:.2f} gen={g} env={e}", flush=True)
                res = run_all_comparators(B, n_steps=args.n_steps, n_traj=args.n_traj,
                                         seed0=42, genotype=g, env_rate=e)
                all_results.extend(res)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, default=str)
    print(f"\nResultados salvos em {out}")


if __name__ == "__main__":
    main()
