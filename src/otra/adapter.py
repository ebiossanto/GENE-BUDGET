"""Adaptador OTRA: envolve o pacote OTRA (redes adaptativas por fluxo de energia).

Tenta importar o módulo `otra_unified` do repositório relacionado; se não
disponível, fornece funções stub para desenvolvimento offline.
"""
from __future__ import annotations

try:
    import sys
    sys.path.insert(0, "D:/redes-adaptativas-fluxo-energetico/codigo")
    from otra_unified import main as otra_main  # type: ignore
    OTRA_AVAILABLE = True
except Exception:
    OTRA_AVAILABLE = False
    otra_main = None


def law_rhs(g, dphi, c, k, gamma):
    """Lei central: tau*g_dot = g*(dphi^2 - c - k*g^(gamma-1))."""
    import numpy as np
    g = np.asarray(g, dtype=float)
    dphi = np.asarray(dphi, dtype=float)
    c = np.asarray(c, dtype=float)
    return g * (dphi**2 - c - k * g ** (gamma - 1.0))
