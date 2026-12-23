"""Compare all static results, certify the mass derivative and test the twist."""

from math import isqrt
from pathlib import Path
from shutil import copyfile

import matplotlib

matplotlib.use("Agg")
import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import fontManager
from medium import effective, g, mass, mu, pi

langs = ["python", "wolfram", "c", "javascript", "rust"]
tables = np.stack([np.loadtxt("build/medium-" + i + ".txt") for i in langs])


def compare(data):
    if (
        data.shape != (5, 2, 11)
        or not np.isfinite(data).all()
        or not (data[:, :, 0] == [4096, 16384]).all()
    ):
        raise ValueError("Incomplete static comparison")
    spread = np.ptp(data, axis=0).max()
    refinement = np.abs(data[:, 0, 1:] - data[:, 1, 1:]).max()
    if spread > 1e-10 or refinement > 1e-8:
        raise ValueError("Static comparison failed")
    return spread, refinement


spread, refinement = compare(tables)
bad = tables.copy()
bad[2, 1, 6] += 0.00001
try:
    compare(bad)
except ValueError:
    print("MEDIUM Rejected an altered stiffness.")
else:
    raise RuntimeError("Invalid evidence accepted")
print(
    "MEDIUM Largest difference across languages and largest change on refinement",
    spread,
    refinement,
)
for name, value in zip(
    [
        "fixed_gap_parameter",
        "relaxed_gap_parameter",
        "mass_derivative_ratio",
        "screened_gap_parameter",
        "screened_coupling",
        "stiffness",
        "number_susceptibility",
        "first_integral",
        "mixed_integral",
        "vector_vacuum_change",
    ],
    tables[0, 1, 1:],
    strict=True,
):
    print("MEDIUM", name, format(value, ".12g"))


# Proof with integer operations. For interval [a,b] in mass, majorize
# k^2/epsilon by its right endpoint at a. At energies below mu for all
# points in the cell, only one branch can give a positive contribution.
def bound(a, b):
    n = 2000
    step = 10**10
    upper = 0
    for j in range(1, n + 1):
        factor = 1 if b is not None and j * j + b * b <= 1200**2 else 2
        # Round the denominator down and the positive term up.
        denominator = isqrt((j * j + a * a) * step**2)
        upper += (factor * j * j * step**2 + denominator - 1) // denominator
    if upper * 100 >= 83 * n * n * step:
        raise ValueError((a, b, upper / (n * n * step)))
    return upper / (n * n * step)


bounds = [bound(a, a + 20) for a in range(0, 800, 20)] + [bound(800, None)]
print("MASS All 41 upper bounds are below 83/100. Largest rounded sum", max(bounds))

# Finite twist check. Form the full four by four matrix, take absolute
# eigenvalues before subtracting the vacuum curvature and extrapolate.
n, d = tables[0, 1, :2]
k = (np.arange(int(n)) + 0.5) / n
weights = k * k / (2 * pi * pi * n)
z = np.diag([1.0, -1.0])
x = np.array([[0.0, 1.0], [1.0, 0.0]])
unit = np.eye(2)


def energy(q, mu, d):
    kinetic = (k / np.sqrt(3))[:, None, None] * np.kron(z, z) + np.sqrt(
        mass**2 + 2 * k * k / 3
    )[:, None, None] * np.kron(x, z)
    H = (
        kinetic
        - mu * np.kron(unit, z)
        + 2 * d * np.kron(unit, x)
        + q * np.kron(z, unit)
    )
    return -np.abs(np.linalg.eigvalsh(H)).sum(axis=1)


zero = energy(0, mu, d) - energy(0, 0, 0)


def finite(q):
    raised = energy(q, mu, d) - energy(q, 0, 0)
    lowered = energy(-q, mu, d) - energy(-q, 0, 0)
    return weights @ (raised + lowered - 2 * zero) / (8 * d * d * q * q)


values = [finite(q) for q in [0.004, 0.002, 0.001]]
extrap = [(4 * b - a) / 3 for a, b in itertools.pairwise(values)]
print(
    "TWIST Finite differences at 0.004, 0.002, 0.001 and extrapolated values",
    *values,
    *extrap,
)
if max(abs(t - tables[0, 1, 6]) for t in extrap) > 2e-7:
    raise ValueError("Independent matrix curvature")

# Plot the gap stationarity equations on the same momentum grid.
fontManager.addfont("../notebooks/fonts/SourceCodePro-Regular.otf")
plt.rcParams.update({"font.family": "Source Code Pro", "font.size": 9})
fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.45), layout="constrained")


def inverse(e, h):
    return 1 / (
        4 * (weights @ (1 / np.hypot(e - mu, 2 * h) + 1 / np.hypot(e + mu, 2 * h)))
    )


grid = np.linspace(0.012, 0.11, 100)
for idx, m, label, c in [
    (1, mass, "Fixed mass", "#075487"),
    (2, 0, "Zero mass", "#007363"),
]:
    e = np.hypot(k, m)
    axes[0].plot(grid, [inverse(e, h) for h in grid], color=c, label=label)
    axes[0].scatter(tables[0, 1, idx], g, c=c, zorder=4)
axes[0].axhline(g, ls=":", c="#384352", label="Fixed coupling")
axes[0].plot(
    grid, [effective(h) for h in grid], color="#b4430b", ls="--", label="Screened model"
)
axes[0].scatter(tables[0, 1, 4], tables[0, 1, 5], c="#b4430b", zorder=4)
axes[0].set(xlabel="Pair amplitude in cutoff units", ylabel="Dimensionless coupling")
axes[0].legend(frameon=False, fontsize=8)
eps = np.hypot(k, mass)
p = np.hypot(eps - mu, 2 * d)
r = np.hypot(eps + mu, 2 * d)


def responses(f):
    l = 1 / (p * (4 * p * p - (4 * d * f) ** 2))
    h = 1 / (r * (4 * r * r - (4 * d * f) ** 2))
    a = weights @ (l + h)
    b = weights @ ((eps - mu) * l - (eps + mu) * h)
    return ((4 * d) ** 2 * (1 - f * f) * a * a, 4 * b * b)


freq = np.linspace(0, 0.999, 130)
terms = np.array([responses(f) for f in freq])
if not (terms[:, 0] > 0).all():
    raise ValueError("Response determinant")
axes[1].plot(freq, terms.sum(axis=1), label="Including mixing", color="#075487")
axes[1].plot(freq, terms[:, 0], label="Diagonal product", color="#b4430b", ls="--")
axes[1].set(
    xlabel="Frequency / pair threshold", ylabel="Negative determinant / frequency²"
)
axes[1].legend(frameon=False, fontsize=8)
for ax in axes:
    ax.grid(color="#d6e0e8")
fig.savefig("results/medium.png", dpi=220)
for lang in langs:
    name = "medium-" + lang + ".txt"
    copyfile(Path("build") / name, Path("results") / name)
