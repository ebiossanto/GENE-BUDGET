"""Tests for real telemetry (v0.4)."""

import pytest

from gene_budget.core.telemetry import SystemTelemetry


def test_telemetry_weights():
    with pytest.raises(ValueError):
        SystemTelemetry(w_cpu=0.0, w_mem=0.0)


def test_telemetry_read():
    try:
        import psutil  # noqa: F401
    except ImportError:
        pytest.skip("psutil not installed")
    t = SystemTelemetry()
    b = t.read()
    assert 0.0 <= b <= 1.0


def test_telemetry_snapshot():
    try:
        import psutil  # noqa: F401
    except ImportError:
        pytest.skip("psutil not installed")
    t = SystemTelemetry()
    snap = t.snapshot()
    assert "cpu_percent" in snap and "budget" in snap
