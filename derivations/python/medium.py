"""Independent shell calculation. Obtain free pressure by finite Gauss sums
and use fourth-order symmetric differences for thermodynamic derivatives.
All quantities are in shell units. No time integration is used.
"""

from pathlib import Path
from shutil import copyfile

import matplotlib
import mpmath as mp
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

mp.mp.dps = 48
points, weights = mp.gauss_quadrature(48, "legendre")


def pressure(mu):
    k = mp.sqrt(mu**2 - 225)
    p = [k * (1 + x) / 2 for x in points]
    free = (
        k
        * mp.fsum(
            w * u**4 / mp.sqrt(u * u + 225) for w, u in zip(weights, p, strict=True)
        )
        / (3 * mp.pi**2)
    )
    gap = 1 / mp.sinh(500 * mp.log(9) / (mu * k))
    return free + mu * k * (mp.sqrt(1 + gap * gap) - 1) / mp.pi**2


def derivatives(mu):
    step = mp.mpf("0.00001")
    a, b, c, d, e = [pressure(mu + i * step) for i in [-2, -1, 0, 1, 2]]
    return (
        c,
        (a - 8 * b + 8 * d - e) / (12 * step),
        (-a + 16 * b - 30 * c + 16 * d - e) / (12 * step**2),
    )


initial = derivatives(mp.mpf(25))[1]


def verify(mu):
    p, n, dn = derivatives(mu)
    rho = (mu + 15) * n - p
    gap = 1 / mp.sinh(500 * mp.log(9) / (mu * mp.sqrt(mu * mu - 225)))
    return [
        mu,
        p,
        n,
        rho,
        gap,
        (initial / n) ** (mp.mpf(1) / 3),
        p / rho,
        n / ((mu + 15) * dn),
    ]


rows = [verify(mp.mpf(25) - mp.mpf(i) / 10) for i in range(31)]
Path("build/medium-python.txt").write_text(
    "".join(" ".join(mp.nstr(v, 18) for v in row) + "\n" for row in rows)
)
languages = ["python", "wolfram", "rust", "c", "javascript"]
tables = []
for lang in languages:
    raw = Path("build/medium-" + lang + ".txt").read_text()
    t = np.loadtxt(raw.replace("*^", "e").splitlines())
    if t.shape != (31, 8) or not np.all(np.isfinite(t)) or not np.all(t > 0):
        raise ValueError(lang)
    if abs(t[:, 2] * t[:, 5] ** 3 - t[0, 2]).max() > 1.0e-10:
        raise ValueError("Comoving density changed")
    tables.append(t)
diff = np.ptp(tables, axis=0) / tables[0]
if diff.max() > 1.0e-12:
    raise ValueError(diff.max())
for lang in languages:
    name = "medium-" + lang + ".txt"
    copyfile("build/" + name, "results/" + name)
mu, p, n, rho, gap, scale, w, speed = tables[0].T
if not (
    np.all(np.diff(scale) > 0) and np.all(np.diff(gap) < 0) and np.all(rho + 3 * p > 0)
):
    raise ValueError("Wrong sign or ordering")
print("MEDIUM maximum relative spread", diff.max())
print("mu pressure number energy gap scale w speed_squared")
for i in [0, -1]:
    print(" ".join(f"{v:.12g}" for v in tables[0][i]))
font = FontProperties(fname="../notebooks/fonts/SourceCodePro-Regular.otf", size=9)
fig, (left, right) = plt.subplots(
    1, 2, figsize=(8, 3.5), layout="constrained", gridspec_kw={"wspace": 0.08}
)
left.plot(scale, gap, color="#164972", lw=2, marker="o", markevery=5, ms=4)
left.set_ylabel("Excitation gap in shell units", fontproperties=font)
right.plot(scale, w, color="#0e7265", label="Pressure / energy", lw=2)
right.plot(scale, speed, color="#aa4c18", ls="--", label="Squared sound speed", lw=2)
right.set_ylabel("Dimensionless ratio", fontproperties=font)
right.legend(prop=font, frameon=False, loc="lower left")
right.set_ylim(0, 0.15)
for ax in [left, right]:
    ax.set_xlabel("Relative scale factor", fontproperties=font)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontproperties(font)
    ax.grid(color="#dae5ec")
fig.savefig("results/medium.png", dpi=225)
