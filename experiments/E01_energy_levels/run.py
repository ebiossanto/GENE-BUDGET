"""E01: simulação mínima de rede GRN adaptativa sob diferentes níveis energéticos."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
import matplotlib.pyplot as plt
from src.grn.adaptive import integrate_adaptation

# Condições iniciais
g0 = np.array([0.5, 0.5])
dx = np.array([1.0, 0.8])
c0 = np.array([0.2, 0.2])

levels = [1.0, 0.75, 0.5, 0.3, 0.15]
results = {}
for B in levels:
    sol = integrate_adaptation(g0, dx, c0, B=B, t_span=(0, 20))
    results[B] = sol
    print(f"B={B:.2f} -> g_final={sol.y[:, -1]}")

# Plot
fig, ax = plt.subplots()
for B in levels:
    sol = results[B]
    ax.plot(sol.t, sol.y[0], label=f"B={B:.2f}")
ax.set_xlabel("t")
ax.set_ylabel("g_0")
ax.set_title("GRN adaptation under energy levels")
ax.legend()
fig.tight_layout()
fig.savefig("results/E01_energy_levels.png")
print("saved results/E01_energy_levels.png")
