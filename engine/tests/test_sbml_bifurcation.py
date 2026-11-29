"""Tests for SBML and bifurcation (v0.3)."""

from gene_budget.bio import (
    ToggleSwitch,
    analyze_bifurcation,
    export_toggle_switch_sbml,
    import_toggle_switch_sbml,
)


def test_sbml_roundtrip():
    circ = ToggleSwitch(alpha1=5.0, alpha2=3.0, hill=2.0, km=0.2)
    xml = export_toggle_switch_sbml(circ)
    recovered = import_toggle_switch_sbml(xml)
    assert recovered.alpha1 == 5.0
    assert recovered.alpha2 == 3.0
    assert recovered.km == 0.2


def test_sbml_default():
    xml = export_toggle_switch_sbml()
    assert "toggle_switch" in xml
    assert "sbml" in xml


def test_bifurcation_energy():
    counts, points = analyze_bifurcation(
        ToggleSwitch(),
        parameter_name="energy",
        parameter_values=[1.0, 0.5, 0.2],
        t_end=10,
        dt=0.05,
    )
    assert set(counts) == {1.0, 0.5, 0.2}
    assert all(n >= 1 for n in counts.values())
    # points é uma lista (pode ser vazia)
    assert isinstance(points, list)
