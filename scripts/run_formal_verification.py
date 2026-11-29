"""Roda a verificação formal de lemas (Z3 SMT) e salva relatório."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.formal_verification import run_all_lemmas

if __name__ == "__main__":
    results = run_all_lemmas()
    for r in results:
        print(f"[{r['status']}] {r['lemma']}: {r['property']}")
    out = Path(__file__).resolve().parents[1] / "results" / "formal_verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"\nRelatorio salvo em {out}")
    failed = [r for r in results if r["status"] not in ("VALID", "SKIPPED")]
    sys.exit(1 if failed else 0)
