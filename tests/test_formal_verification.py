"""Tests for formal verification (Z3 SMT lemmas)."""

from src.formal_verification import run_all_lemmas, Z3_AVAILABLE


def test_all_lemmas_valid_or_skipped():
    results = run_all_lemmas()
    assert len(results) >= 6
    for r in results:
        assert r["status"] in ("VALID", "SKIPPED"), f"{r['lemma']}: {r['status']}"


def test_z3_available():
    assert Z3_AVAILABLE is True
