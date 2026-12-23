"""Compare the probes, then plot the interval and model dependences."""

from pathlib import Path
from shutil import copyfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import fontManager


def read(name):
    return np.loadtxt(Path(name).read_text().replace("*^", "e").splitlines())


names = [
    "probes-" + s + ".txt" for s in ["python", "wolfram", "rust", "javascript", "c"]
]


def compare(a):
    if (
        a.shape != (5, 10, 5)
        or not np.isfinite(a).all()
        or np.ptp(a, axis=0).max() > 1e-11
    ):
        raise ValueError("Inconsistent polynomial evaluations")


data = np.stack([read("build/" + f) for f in names])
compare(data)
bad = data.copy()
bad[0, 3, 4] += 0.0001
try:
    compare(bad)
except ValueError:
    print("RADIUS Rejected a displaced mass value.")
else:
    raise RuntimeError("Comparison accepted the displaced value")
print(
    "RADIUS Maximum difference at the five evaluation points",
    np.ptp(data, axis=0).max(),
)
for f in names + ["rational.txt"]:
    copyfile("build/" + f, "results/" + f)
fontManager.addfont("../notebooks/fonts/SourceCodePro-Regular.otf")
plt.rcParams.update({"font.family": "Source Code Pro", "font.size": 9})
fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.3), layout="constrained")
a, b = axes
for ax in axes:
    ax.grid(color="#d6e1ea")
    ax.axhspan(9.9457, 9.9460, color="#b8e2dc", label="Proven interval")
    ax.set(xlabel="Outer radius", xticks=[14, 16, 18])
for lang, mark, color, label in [
    ("cv", "o", "#075487", "CVODE"),
    ("ida", "x", "#b4430b", "IDA"),
]:
    table = read("../derivations/results/radius" + lang + ".txt")[-3:]
    assert 9.9457 < table[-1, 5] < 9.9460 and abs(table[-1, 5] - 9.948) > 0.0005
    for ax in axes:
        ax.plot(
            table[:, 0],
            table[:, 5],
            color=color,
            mfc="white",
            ms=7,
            marker=mark,
            label=label,
        )
a.axhline(9.948, color="#992244", ls="--", label="Printed 9.948")
a.set(ylabel="Mass and radius product", ylim=(9.9454, 9.9483))
a.legend(loc="center", ncol=2, fontsize=8, frameon=False)
b.set(ylim=(9.94565, 9.94605), title="Near the certified interval")
for ax in axes:
    ax.ticklabel_format(style="plain", useOffset=False, axis="y")
fig.savefig("results/radius.png", dpi=210)
fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.25), layout="constrained")
n = np.arange(2, 61)
for factor, text, color in [
    (0.5 + 0 * n, "Fixed weight", "#075487"),
    (1 - 1 / n, "Linear growth", "#b4430b"),
    (1 - 1 / n**2, "Quadratic growth", "#007363"),
]:
    axes[0].plot(n, factor**n, label=text, color=color)
axes[0].set(xlabel="Number of links", ylabel="Dressed correlation")
x = np.geomspace(1, 100, 250)
for rate, color in [(0, "#075487"), (1, "#b4430b"), (3, "#007363")]:
    axes[1].plot(
        x,
        1 / (1 + rate * (1 - 1 / x)),
        label="Rate coefficient " + str(rate),
        color=color,
    )
axes[1].set(xscale="log", xlabel="Inverse temperature ratio", ylabel="Yield")
for ax in axes:
    ax.set_ylim(-0.03, 1.06)
    ax.legend(loc="best", fontsize=8, frameon=False)
    ax.grid(color="#d6e1ea")
fig.savefig("results/limits.png", dpi=210)
