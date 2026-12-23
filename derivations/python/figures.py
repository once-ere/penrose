"""Plot the stationary potential and five-language numerical comparisons.

Rerun in derivations after numeric.sh. Inputs are dimensionless. Solid
markers denote calculated values, lines show the selected approximation.
"""

import csv
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FormatStrFormatter

font = FontProperties(fname="../notebooks/fonts/SourceCodePro-Regular.otf", size=9)
with Path("results/numeric.tsv").open() as f:
    value = {
        r["quantity"]: float(r["fine_python"])
        for r in csv.DictReader(f, delimiter="\t")
    }
blue = "#10476d"
green = "#08746a"
rust = "#b74915"
fig, axes = plt.subplots(
    2,
    2,
    figsize=(8, 6.7),
    layout="constrained",
    gridspec_kw={"wspace": 0.06, "hspace": 0.06},
)


def style(ax, title, x, y):
    ax.set_title(title, loc="left", fontproperties=font, color=blue)
    ax.set_xlabel(x, fontproperties=font)
    ax.set_ylabel(y, fontproperties=font)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontproperties(font)
    ax.grid(color="#dae6ed")
    ax.set_axisbelow(True)
    ax.legend(frameon=False, prop=font)


def potential(x, g):
    t = x * x
    return (
        1.0e4
        * (
            t / g
            - (2 + t) * np.sqrt(1 + t)
            + t * t * np.arcsinh(1 / np.maximum(abs(x), 1.0e-16))
            + 2
        )
        / (4 * np.pi**2)
    )


x = np.linspace(-0.55, 0.55, 501)
a = axes[0, 0]
a.plot(x, potential(x, 0.6), c=blue, label="Pseudoscalar")
a.plot(x, potential(x, 0.4), c=green, ls="--", label="Scalar")
y = value["M"]
a.scatter([-y, y], [1.0e4 * value["V"]] * 2, c=rust, zorder=3)
assert abs(potential(y, 0.6) - 1.0e4 * value["V"]) < 1.0e-7
a.set_ylim(-8, 25)
style(
    a,
    "A   Two directions in field space",
    "Field in cutoff units",
    "Potential times 10,000",
)
b = axes[0, 1]
k = np.linspace(0.008, 0.04, 400)
s = np.sqrt(k * np.hypot(k, y) / (2 * np.pi**2))


def f(m):
    return np.log1p((2 * k / m) ** 2) / (4 * k * k)


b.plot(
    k,
    (f(s) / 4 - f(value["mW"]) - 0.09 * f(0.6 * s)) / 8,
    color=green,
    label="Dilute gas",
)
b.axhline(0, lw=0.85, c=blue)
b.scatter([value["crossing"]], [0], color=rust, zorder=3)
style(
    b,
    "B   A conditional change of sign",
    "Fermi momentum in cutoff units",
    "Exchange in cutoff units",
)
c = axes[1, 0]
c.plot(
    [8, 12, 16],
    [1e5 * value["binding" + str(n)] for n in [8, 12, 16]],
    "o-",
    c=blue,
    label="Full repulsion",
)
c.axhline(-1.4295, ls="--", c=rust, label="Printed value")
c.yaxis.set_major_formatter(FormatStrFormatter("%.4f"))
c.set_xticks([8, 12, 16])
style(
    c, "C   Lowest variational energy", "Exponential basis size", "Energy times 100,000"
)
d = axes[1, 1]
d.bar(
    [0, 1],
    [value["pressure95"], value["pressure50"]],
    width=0.48,
    color=[green, blue],
    label="One period",
)
d.set_xticks([0, 1], ["0.95", "0.50"])
d.set_ylim(-0.026, 0.003)
style(
    d,
    "D   Average pressure",
    "Lower amplitude / equilibrium",
    "Pressure / energy density",
)
fig.savefig("results/benchmarks.png", dpi=230)
print("FIGURE", len(value), "available quantities")
