"""Check two Friedmann evolutions with independent static quadrature.
Only CVODE and IDA advance time. The Python tests use finite Gauss sums.
"""

from pathlib import Path
from shutil import copyfile

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

mass, d0, zt = np.loadtxt("results/values-python.txt")[-1, [1, 5, 8]]


def modes(n):
    k, w = np.polynomial.legendre.leggauss(n)
    k = (k + 1) / 2
    offsets = np.hypot(k, mass)[:, None] + np.array([-0.6, 0.6])
    return offsets, k[:, None] ** 2 * w[:, None] / (4 * np.pi**2)


def verify(n):
    offsets, w = modes(n)
    e0 = np.hypot(offsets, 2 * d0)

    def branch(x):
        energies = np.hypot(offsets, 2 * d0 * x)
        u = np.sum(w * (energies - e0) ** 2 / e0) / (16 * zt * d0**4)
        force = x * np.sum(w * (energies - e0) / (e0 * energies)) / (4 * zt * d0**2)
        return u, force

    # Estimate the ordinary first derivative using only the potential at
    # four displaced amplitudes. The equation of motion uses V'(x)/2.
    delta = 1.0e-4
    for x in (0.5, 0.95, 1.0, 1.2):
        a, b, c, d = (branch(x + j * delta)[0] for j in (-2, -1, 1, 2))
        derivative = (a - 8 * b + 8 * c - d) / (12 * delta)
        if abs(derivative / 2 - branch(x)[1]) > 1.0e-10:
            raise ValueError("Coefficient of the first derivative")
    print(
        "EXPANSION V'(x)/2 verified by finite differences at four amplitudes, quadrature resolution",
        n,
    )

    def root(lam):
        # Newton iteration using the analytical derivative of the density.
        d = d0
        for _ in range(12):
            e = np.hypot(offsets, 2 * d)
            f = -4 * d * np.sum(w / e)
            df = -4 * np.sum(w * offsets**2 / e**3)
            slope = 1 + (3.155906 - 6 * lam * f * f) * df
            r = d + 3.155906 * f - 2 * lam * f**3
            if slope <= 0 or d <= 0:
                raise ValueError("stationary branch")
            if abs(r) < 1.0e-15:
                if lam == 0:
                    if abs(slope - 16 * 3.155906 * d * d * zt) > 1.0e-8:
                        raise ValueError("gap derivative")
                    print(
                        "EXPANSION derivative of stationary amplitude with respect to the quartic coefficient at zero",
                        2 * f**3 / slope,
                    )
                return d
            d -= r / slope
        raise ValueError("stationarity residual")

    return [n, *branch(0.5), *branch(0.95), *[root(t) for t in (0, 1, 10)]]


def load(name):
    text = Path("build/expand-" + name + ".txt").read_text()
    t = np.loadtxt(text.replace("*^", "e").splitlines())
    if not np.isfinite(t).all():
        raise ValueError(name)
    return t


def trajectories(name):
    # Columns are grid, starting amplitude, time, amplitude, derivative,
    # scale, energy ratio, comoving energy ratio, method-specific residual.
    data = load(name).reshape(2, 2, 481, 9)
    offsets, w = modes(128)
    e0 = np.hypot(offsets, 2 * d0)

    def potential(x):
        en = np.hypot(offsets, 2 * d0 * x)
        return np.sum(w * (en - e0) ** 2 / e0) / (16 * zt * d0**4)

    for n, sets in zip([256, 512], data, strict=True):
        for x0, rows in zip([0.5, 0.95], sets, strict=True):
            grid, start, time, x, v, a, r, q, err = rows.T
            if not (
                np.all(grid == n)
                and np.all(start == x0)
                and x[0] == x0
                and abs(v[0]) < 1.0e-15
                and a[0] == 1
                and np.all(np.diff(a) > 0)
                and np.all(x > 0)
            ):
                raise ValueError("initial data or branch")
            np.testing.assert_allclose(
                time, np.arange(481) * np.pi / 40, atol=2e-14, rtol=0
            )
            np.testing.assert_allclose(
                r,
                (v * v + np.array([potential(t) for t in x])) / potential(x0),
                atol=2e-8,
                rtol=0,
            )
            np.testing.assert_allclose(q, r * a**3, atol=2e-12, rtol=0)
            if abs(err).max() > 1e-7 or np.ptp(q) < 1.0e-3:
                raise ValueError("conservation or constant comoving energy")
            if n == 512:
                print(
                    "EXPANSION",
                    name,
                    x0,
                    "range",
                    q.min(),
                    q.max(),
                    "final scale",
                    a[-1],
                    "final ratio",
                    q[-1],
                )
    change = abs(data[0, :, :, 3:8] - data[1, :, :, 3:8]).max()
    if change > 1e-7:
        raise ValueError("grid dependence")
    print(
        "EXPANSION",
        name,
        "maximum refinement change",
        change,
        "maximum residual",
        abs(data[:, :, :, -1]).max(),
    )
    return data


def compare(a, b):
    # Reject disagreement even if both trajectories separately conserve energy.
    spread = abs(a[:, :, :, 3:8] - b[:, :, :, 3:8]).max()
    if not np.isfinite(spread) or spread > 1.0e-7:
        raise ValueError("independent evolution")
    return spread


np.savetxt("build/expand-python.txt", [verify(n) for n in (256, 512)], fmt="%.16g")
languages = ["python", "rust", "wolfram", "javascript", "c"]
tables = np.stack([load(name) for name in languages])
if (
    tables.shape != (5, 2, 8)
    or np.ptp(tables, axis=0).max() > 1.0e-9
    or not (np.diff(tables[:, :, 5:], axis=2) < 0).all()
):
    raise ValueError("static results")
print("EXPANSION maximum static difference", np.ptp(tables, axis=0).max())
print(
    "EXPANSION quadrature resolution, V(x) and V'(x)/2 at x = 0.5 and 0.95, stationary amplitudes at quartic coefficients 0, 1, 10"
)
print(" ".join(f"{x:.13g}" for x in tables[0, -1]))
cv = trajectories("cv")
ida = trajectories("ida")
print("EXPANSION maximum trajectory difference", compare(cv, ida))
bad = ida.copy()
bad[1, 0, 20, 7] += 1.0e-4
try:
    compare(cv, bad)
except ValueError:
    print("EXPANSION deliberately altered energy rejected")
else:
    raise ValueError("negative control")
for name in [*languages, "ida", "cv"]:
    path = "expand-" + name + ".txt"
    copyfile("build/" + path, "results/" + path)
font = FontProperties(fname="../notebooks/fonts/SourceCodePro-Regular.otf", size=9)
fig, axes = plt.subplots(2, 2, figsize=(8.2, 4.35), layout="constrained", sharex=True)
for j, rows in enumerate(cv[1]):
    tau = rows[:, 2] / (2 * np.pi)
    for i, col in enumerate([3, 7]):
        ax = axes[i, j]
        ax.axhline(1, color="#8496a4", lw=0.9, ls="--")
        ax.plot(tau, rows[:, col], color="#144969", lw=1.5, label="CVODE")
        ax.plot(
            tau[::15],
            ida[1, j, ::15, col],
            ls="none",
            marker="o",
            ms=3.5,
            mfc="white",
            color="#ac4c1e",
            label="IDA",
        )
        ax.set_xlim(0, 6)
        ax.grid(color="#dde6ea")
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set_fontproperties(font)
    axes[0, j].set_title(f"Initial amplitude ratio {rows[0, 1]:g}", fontproperties=font)
    axes[1, j].set_xlabel("Time in linear periods", fontproperties=font)
axes[0, 0].set_ylabel("Amplitude ratio", fontproperties=font)
axes[1, 0].set_ylabel("Comoving energy ratio", fontproperties=font)
axes[0, 0].legend(prop=font, loc="lower right", frameon=False, ncol=2)
fig.savefig("results/expansion.png", dpi=230)
