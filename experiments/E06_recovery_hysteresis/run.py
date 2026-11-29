"""E06: histerese — recuperação após restauração de energia."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.grn.hysteresis import run_hysteresis_experiment

GENOTYPES = ["symmetric", "asymmetric"]
ENV_RATES = ["slow", "medium", "fast"]


def main():
    all_results = []
    for g in GENOTYPES:
        for e in ENV_RATES:
            print(f"\n=== gen={g} env={e} ===")
            res = run_hysteresis_experiment(n_seeds=10, seed0=42, genotype=g, env_rate=e)
            hyst_count = sum(1 for r in res if r["hysteresis"])
            mean_dist = sum(r["hysteresis_dist"] for r in res) / len(res)
            print(f"  histerese: {hyst_count}/{len(res)} | dist média: {mean_dist:.4f}")
            all_results.extend(res)

    out = Path(__file__).resolve().parents[2] / "results" / "E06_hysteresis.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, default=str)
    print(f"\nResultados salvos em {out}")


if __name__ == "__main__":
    main()
