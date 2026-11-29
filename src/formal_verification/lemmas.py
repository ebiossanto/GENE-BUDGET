"""Verificação formal de lemas via Z3 SMT (padrão do Laboratório de Sistemas Complexos)."""

from __future__ import annotations

try:
    from z3 import *
    Z3_AVAILABLE = True
except ImportError:
    Z3_AVAILABLE = False


def _check_unsat(s: "Solver") -> bool:
    return s.check() == unsat


def verify_irea_bounds() -> dict:
    if not Z3_AVAILABLE:
        return {"lemma": "irea_bounds", "status": "SKIPPED", "reason": "z3 not available"}
    aB, aH = Reals("aB aH")
    s = Solver()
    s.add(aH > 0, aB >= 0, aB <= aH)
    irea = 1 - aB / aH
    s.add(Or(irea < 0, irea > 1))
    valid = _check_unsat(s)
    return {"lemma": "irea_bounds", "status": "VALID" if valid else "INVALID", "property": "0 <= IREA <= 1"}


def verify_irea_monotonicity() -> dict:
    if not Z3_AVAILABLE:
        return {"lemma": "irea_monotonicity", "status": "SKIPPED", "reason": "z3 not available"}
    aB1, aB2, aH = Reals("aB1 aB2 aH")
    s = Solver()
    s.add(aH > 0, aB1 >= 0, aB2 >= 0, aB1 <= aH, aB2 <= aH, aB1 <= aB2)
    irea1 = 1 - aB1 / aH
    irea2 = 1 - aB2 / aH
    s.add(irea1 < irea2)
    valid = _check_unsat(s)
    return {"lemma": "irea_monotonicity", "status": "VALID" if valid else "INVALID",
            "property": "aB1<=aB2 => IREA(aB1)>=IREA(aB2)"}


def verify_regret_nonneg() -> dict:
    if not Z3_AVAILABLE:
        return {"lemma": "regret_nonneg", "status": "SKIPPED", "reason": "z3 not available"}
    uo, uc = Reals("uo uc")
    s = Solver()
    s.add(uo >= uc)
    regret = uo - uc
    s.add(regret < 0)
    valid = _check_unsat(s)
    return {"lemma": "regret_nonneg", "status": "VALID" if valid else "INVALID",
            "property": "u_opt>=u_chosen => Regret>=0"}


def verify_resilience_positivity() -> dict:
    if not Z3_AVAILABLE:
        return {"lemma": "resilience_positivity", "status": "SKIPPED", "reason": "z3 not available"}
    la, ld = Reals("la ld")
    s = Solver()
    s.add(la > 0, ld > 0)
    r = la / ld
    s.add(r <= 0)
    valid = _check_unsat(s)
    return {"lemma": "resilience_positivity", "status": "VALID" if valid else "INVALID",
            "property": "la>0,ld>0 => R*>0"}


def verify_threshold_range() -> dict:
    if not Z3_AVAILABLE:
        return {"lemma": "threshold_range", "status": "SKIPPED", "reason": "z3 not available"}
    B, theta0, alpha = Reals("B theta0 alpha")
    s = Solver()
    s.add(B >= 0, B <= 1, alpha >= 0)
    theta = theta0 + alpha * (1 - B)
    s.add(Or(theta < theta0, theta > theta0 + alpha))
    valid = _check_unsat(s)
    return {"lemma": "threshold_range", "status": "VALID" if valid else "INVALID",
            "property": "B in [0,1], alpha>=0 => theta in [theta0, theta0+alpha]"}


def verify_abv_positivity() -> dict:
    """Lema: ABV_E = atp_busca/atp_verif > 0 quando ambos > 0."""
    if not Z3_AVAILABLE:
        return {"lemma": "abv_positivity", "status": "SKIPPED", "reason": "z3 not available"}
    ab, av = Reals("ab av")
    s = Solver()
    s.add(ab > 0, av > 0)
    abv = ab / av
    s.add(abv <= 0)
    valid = _check_unsat(s)
    return {"lemma": "abv_positivity", "status": "VALID" if valid else "INVALID",
            "property": "atp_busca>0,atp_verif>0 => ABV_E>0"}


def run_all_lemmas() -> list[dict]:
    return [
        verify_irea_bounds(),
        verify_irea_monotonicity(),
        verify_regret_nonneg(),
        verify_resilience_positivity(),
        verify_threshold_range(),
        verify_abv_positivity(),
    ]


if __name__ == "__main__":
    import json
    results = run_all_lemmas()
    for r in results:
        print(f"[{r['status']}] {r['lemma']}: {r['property']}")
    with open("formal_verification_report.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print("\nRelatorio salvo em formal_verification_report.json")
