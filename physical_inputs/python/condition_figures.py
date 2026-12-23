"""Illustrate the conditional calculations and check their plotted ordinates.

Run with bash physical_inputs/conditions.sh. Outputs are under results.
The curves use analytic expressions, with no time integration.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import fontManager

home = Path(__file__).resolve().parents[1]
fontManager.addfont(home.parent / "notebooks/fonts/SourceCodePro-Regular.otf")
plt.rcParams.update(
    {
        "font.family": "Source Code Pro",
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)
navy, green, red = "#155183", "#00695C", "#AC461B"


def compare(x, y):
    if not np.allclose(x, y, atol=2e-13, rtol=2e-13):
        raise ValueError("The two expressions disagree")


# Pair amplitude and unoccupied levels. Constants in the second graph
# specify exp(2/g) and the upper edge of the interval of unoccupied levels is one.
fig, (a, b) = plt.subplots(1, 2, figsize=(8.7, 3.35), layout="constrained")
r = np.linspace(0, 2, 401)
for alpha, color in [(0, navy), (1, green), (2, red)]:
    y = r**2 * ((r - 1) ** 2 + alpha - 1)
    compare(y, alpha * r**2 - 2 * r**3 + r**4)
    a.plot(r, y, color=color, label=f"α = {alpha}")
    points = [1.5] if alpha == 0 else ([0, 1] if alpha == 1 else [0])
    a.scatter(
        points,
        [np.min(y)] * len(points),
        facecolor="white",
        edgecolor=color,
        zorder=3,
        clip_on=False,
    )
a.set(
    xlabel="Pair amplitude",
    ylabel="Energy density",
    title="Energy at the minimizing phase",
    ylim=(-2, 8.5),
    xlim=(0, 2),
)
a.legend(frameon=False, loc="upper left")
# Plot only the segment on which the level lies at or below zero.
low = np.linspace(0, 1 / 3, 201)
binding = 1 - 3 * low
compare(np.log((2 + binding) / (2 * low + binding)), np.log(3))
b.plot(low, binding, color=navy, lw=2)
b.scatter([0, 0.25, 1 / 3], [1, 0.25, 0], color=navy, zorder=3)
b.axhline(0, color=red, ls=":")
b.set(
    xlabel="Lower energy divided by upper energy",
    ylabel="Binding energy / upper energy",
    title="Restriction to unoccupied levels",
    xticks=[0, 0.125, 0.25, 1 / 3],
    xticklabels=["0", "1/8", "1/4", "1/3"],
)
for ax in (a, b):
    ax.grid(color="#dce3e6")
fig.savefig(home / "results/occupation.png", dpi=210)
plt.close(fig)

# The longitudinal cancellation is exact for all positive gauge parameters.
fig, (a, b) = plt.subplots(1, 2, figsize=(8.7, 3.35), layout="constrained")
s = np.linspace(0, 5, 151)
for gauge, style, color in [(1, ":", red), (3, "--", green)]:
    raw = 3 / (s + 1) - (1 - gauge) * s / ((s + 1) * (s + gauge))
    compare(raw + s / (s + gauge), 1 + 2 / (s + 1))
    a.plot(s, raw, ls=style, color=color, label=f"Vector, ξ = {gauge}")
a.plot(s, 1 + 2 / (s + 1), color=navy, label="Vector and phase")
a.set(
    xlabel="Squared momentum / squared mass",
    ylabel="Mass squared times trace",
    title="Exchange at zero frequency",
)
a.legend(loc="upper right", frameon=False, fontsize=8)
# Dimensionless time is the product of angular frequency and proper time.
t = np.linspace(1, 20, 1500)
ratio = 1 - np.sin(2 * t) / t + (np.sin(t) / t) ** 2
compare(ratio, (np.cos(t) - np.sin(t) / t) ** 2 + np.sin(t) ** 2)
bound = 1 / t + 1 / t**2
if np.any(np.abs(ratio - 1) > bound):
    raise ArithmeticError("Comoving energy outside the analytic bounds")
b.fill_between(t, 1 - bound, 1 + bound, color="#d6efea", label="Error bound")
b.axhline(1, ls="--", color=red, label="Late-time limit")
b.plot(t, ratio, color=navy, label="Exact ratio")
b.set(
    xlabel="Angular frequency times time",
    ylabel="Comoving energy / limit",
    title="Homogeneous massive scalar",
    ylim=(-1.05, 3.05),
    xlim=(1, 20),
)
b.legend(frameon=False, fontsize=8, loc="upper right")
for ax in (a, b):
    ax.grid(color="#dce3e6")
fig.savefig(home / "results/exchange.png", dpi=210)
plt.close(fig)
try:
    compare(ratio + 0.001, ratio)
except ValueError:
    print("DILUTION Rejected the changed comoving energy.")
else:
    raise ArithmeticError("Invalid result accepted")
