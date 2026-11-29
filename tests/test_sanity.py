"""Sanity tests for GENE-BUDGET scaffolding."""

def test_import():
    import src
    assert src.__version__ == "0.0.1"

def test_placeholder():
    assert 1 + 1 == 2
