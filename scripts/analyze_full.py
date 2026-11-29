"""Análise estatística completa (§7)."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.statistics.full_analysis import full_analysis

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="results/E01_toggle_switch_full.json")
    parser.add_argument("--output", default="results/E01_full_analysis.json")
    args = parser.parse_args()

    report = full_analysis(args.input)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, default=str)
    print(f"Relatório salvo em {out}")

    print("\n=== ANOVA ===")
    for m, r in report["anova"].items():
        print(f"  {m:28s} F={r['F']:10.2f} p={r['p']:.2e}")
    print("\n=== Benjamini-Hochberg (α=0.05) ===")
    for m, rej in report["benjamini_hochberg_reject"].items():
        print(f"  {m:28s} {'REJEITA H0' if rej else 'não rejeita'}")
    print(f"\nN observações: {report['n_observations']}")
    if report.get("mixed_model") and "error" not in report["mixed_model"]:
        print("Modelo misto: convergiu" if report["mixed_model"].get("converged") else "Modelo misto: não convergiu")
