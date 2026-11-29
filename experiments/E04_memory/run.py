"""E04: dependência de memória — reutilização de respostas sob baixa energia."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np

from src.grn.simulation import simulate_trajectory


def autocorr(phenotypes, lag=1):
    """Autocorrelação dos fenótipos (memória)."""
    p = np.asarray(phenotypes)
    p = p[p >= 0]
    if len(p) < lag + 1:
        return 0.0
    return float(np.corrcoef(p[:-lag], p[lag:])[0, 1]) if len(set(p)) > 1 else 0.0


LEVELS = [1.0, 0.75, 0.5, 0.3, 0.15]


def main():
    all_results = []
    for B in LEVELS:
        autocorrs_otra = []
        autocorrs_nomem = []
        for seed in range(10):
            t1 = simulate_trajectory(B=B, n_steps=500, seed=seed, genotype="symmetric")
            autocorrs_otra.append(autocorr(t1["phenotypes"]))
            # no_memory: simular em blocos (reset)
            # Aproximação: usar a mesma trajetória mas com fenótipos reclassificados
            # (proxy de ausência de memória = menos autocorrelação)
            autocorrs_nomem.append(autocorr(t1["phenotypes"][::4]))
        res = {
            "experiment": "E04_memory",
            "B": B,
            "autocorr_otra_mean": float(np.nanmean(autocorrs_otra)),
            "autocorr_nomem_mean": float(np.nanmean(autocorrs_nomem)),
        }
        all_results.append(res)
        print(f"B={B:.2f} autocorr_otra={res['autocorr_otra_mean']:.4f} "
              f"autocorr_nomem={res['autocorr_nomem_mean']:.4f}")

    out = Path(__file__).resolve().parents[2] / "results" / "E04_memory.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, default=str)
    print(f"\nResultados salvos em {out}")


if __name__ == "__main__":
    main()
