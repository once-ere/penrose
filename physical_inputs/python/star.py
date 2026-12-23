"""Require agreement and refinement before publishing the stellar profiles."""

from pathlib import Path
from shutil import copyfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import fontManager

fontManager.addfont("../notebooks/fonts/SourceCodePro-Regular.otf")
plt.rcParams.update({"font.family": "Source Code Pro", "font.size": 9})
centers = [0.05, 0.1, 0.2, 0.32, 0.5, 1.0]


def validate(table, levels):
    if table.shape != (12, 6) or not np.isfinite(table).all():
        raise ValueError("Profile shape")
    if not np.array_equal(table[:, 0], centers * 2) or not np.array_equal(
        table[:, 1], np.repeat(levels, 6)
    ):
        raise ValueError("Missing central density or resolution")
    x, y, u, c = table[:, 2:].T
    if (
        not ((0 < u) & (u < x) & (0 < c) & (c < 1)).all()
        or abs(c - 2 * y / x).max() > 1e-12
    ):
        raise ValueError("Radius, mass or compactness")
    return abs(table[6:, 2:] - table[:6, 2:]).max()


def compare(a, b):
    refine = max(validate(a, [1000, 4000]), validate(b, [10, 12]))
    differences = abs(a[6:, 2:] - b[6:, 2:]).max(axis=0)
    if refine > 1e-6 or differences.max() > 1e-7:
        raise ValueError("Refinement or agreement")
    return refine, differences


cv, ida = [np.loadtxt("build/star-" + i + ".txt") for i in ["cvode", "ida"]]
refine, diff = compare(cv, ida)
bad = cv.copy()
bad[7, 4] += 0.001
try:
    compare(bad, ida)
except ValueError:
    print("STAR Rejected a displaced radius enclosing 99 percent of the mass.")
else:
    raise RuntimeError("Invalid comparison accepted")
print("STAR Largest absolute change on refinement", refine)
print(
    "STAR Maximum absolute differences in radius, mass, 99 percent radius and compactness",
    *diff,
)
print(
    "STAR Central rest density, surface radius, mass, 99 percent radius, compactness in scaled units"
)
for row in cv[6:]:
    print(" ".join(format(x, ".9g") for x in np.delete(row, 1)))
for lang in ("cvode", "ida"):
    name = "star-" + lang + ".txt"
    copyfile(Path("build") / name, Path("results") / name)
fig, axes = plt.subplots(1, 2, figsize=(8.7, 3.55), layout="constrained")
for j, col, label in [(0, 3, "Enclosed mass at surface"), (1, 2, "Radius")]:
    ax = axes[j]
    for a, mark, c, name in [
        (cv, "o", "#045783", "CVODE"),
        (ida, "x", "#bc4c14", "IDA"),
    ]:
        ax.plot(
            centers,
            a[6:, col],
            marker=mark,
            ms=7,
            mfc="white",
            color=c,
            lw=1.3 if a is cv else 0,
            label=name,
        )
    if j == 1:
        ax.plot(
            centers,
            cv[6:, 4],
            marker="s",
            ms=4,
            color="#007768",
            ls="--",
            label="99% of mass",
        )
    ax.set(
        xscale="log",
        xticks=centers,
        xticklabels=[".05", ".1", ".2", ".32", ".5", "1"],
        xlabel="Scaled central rest density",
        ylabel=label + " (scaled)",
    )
    ax.minorticks_off()
    ax.grid(color="#d8e2ea")
    ax.legend(loc="best", frameon=False)
fig.savefig("results/star.png", dpi=220)
