"""Analisa resultados da Fase I e gera relatório."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.statistics.analysis import run_analysis

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="results/E01_toggle_switch_full.json")
    parser.add_argument("--output", default="results/E01_analysis.json")
    args = parser.parse_args()

    report = run_analysis(args.input)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"Relatório salvo em {out}")

    # Resumo
    ov = report["overall_visited"]
    print("\n=== ANOVA (visited_states) ===")
    print(f"F={ov['anova_F']:.3f} p={ov['anova_p']:.2e}")
    print("\nMédias por comparador:")
    for k, v in sorted(ov["group_means"].items()):
        print(f"  {k:22s} {v:8.2f}")
    print("\nCohen's d vs otra:")
    for k, v in sorted(ov["cohens_d_vs_otra"].items()):
        print(f"  {k:22s} {v:8.3f}")
