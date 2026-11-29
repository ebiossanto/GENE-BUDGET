"""Telemetria energética real via psutil (v0.4).

Lê uso de CPU e memória e converte em orçamento normalizado [0,1].
Pensado para hardware embarcado (Raspberry Pi/ESP32) e desktops.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class SystemTelemetry:
    """Monitor de telemetria real (psutil opcional).

    `budget` = 1 - (w_cpu*cpu + w_mem*mem), normalizado em [0,1].
    """

    w_cpu: float = 0.6
    w_mem: float = 0.4
    _psutil: Any = field(default=None, repr=False)

    def __post_init__(self):
        if self.w_cpu < 0 or self.w_mem < 0 or self.w_cpu + self.w_mem <= 0:
            raise ValueError("weights must be nonnegative and sum > 0")
        try:
            import psutil

            self._psutil = psutil
        except ImportError:
            self._psutil = None

    def read(self) -> float:
        """Lê uso atual e retorna orçamento em [0,1]."""
        if self._psutil is None:
            raise RuntimeError("psutil not installed; telemetry unavailable")
        cpu = self._psutil.cpu_percent(interval=None) / 100.0
        mem = self._psutil.virtual_memory().percent / 100.0
        load = self.w_cpu * cpu + self.w_mem * mem
        return float(max(0.0, min(1.0, 1.0 - load)))

    def snapshot(self) -> dict:
        """Retorna telemetria detalhada (não determinística)."""
        if self._psutil is None:
            raise RuntimeError("psutil not installed; telemetry unavailable")
        return {
            "cpu_percent": self._psutil.cpu_percent(interval=None),
            "memory_percent": self._psutil.virtual_memory().percent,
            "budget": self.read(),
        }
