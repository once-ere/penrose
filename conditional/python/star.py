"""Require agreement and refinement before publishing the stellar profiles."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import fontManager

fontManager.addfont("../notebooks/fonts/SourceCodePro-Regular.otf")
plt.rcParams.update({"font.family": "Source Code Pro", "font.size": 9})
centers = [0.05, 0.1, 0.2, 0.30, 0.315, 0.317, 0.318, 0.319, 0.32, 0.33, 0.5, 1.0]


def validate(table, levels):
    if table.shape != (24, 6) or not np.isfinite(table).all():
        raise ValueError("Profile shape")
    if not np.array_equal(table[:, 0], centers * 2) or not np.array_equal(
        table[:, 1], np.repeat(levels, 12)
    ):
        raise ValueError("Missing central density or resolution")
    x, y, u, c = table[:, 2:].T
    if (
        not ((0 < u) & (u < x) & (0 < c) & (c < 1)).all()
        or abs(c - 2 * y / x).max() > 1e-12
    ):
        raise ValueError("Radius, mass or compactness")
    return abs(table[12:, 2:] - table[:12, 2:]).max()


def compare(a, b):
    refine = max(validate(a, [1000, 4000]), validate(b, [10, 12]))
    differences = abs(a[12:, 2:] - b[12:, 2:]).max(axis=0)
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
    print("TURNING Rejected a displaced radius enclosing 99 percent of the mass.")
else:
    raise RuntimeError("Invalid comparison accepted")
print("TURNING Largest absolute change on refinement", refine)
print(
    "TURNING Maximum absolute differences in radius, mass, 99 percent radius and compactness",
    *diff,
)
print(
    "TURNING Central rest density, surface radius, mass, 99 percent radius, compactness in scaled units"
)
for row in cv[12:]:
    print(" ".join(format(x, ".9g") for x in np.delete(row, 1)))
# Locate the largest sampled mass at both resolutions. Do not extrapolate
# stability from a plot. Test the signs on each side of the sampled maximum.
for data in (cv, ida):
    for chunk in np.split(data, 2):
        assert np.argmax(chunk[:, 3]) == 6
        assert np.all(np.diff(chunk[:7, 3]) > 0) and np.all(np.diff(chunk[6:, 3]) < 0)
        print(
            "TURNING sampled central maximum and differences against neighbors",
            chunk[6, 0],
            chunk[6, 3] - chunk[[5, 7], 3],
        )
fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.5), layout="constrained")
for ax, slice_ in zip(axes, [slice(12, 24), slice(16, 21)], strict=True):
    for table, marker, color, label in [
        (cv, "o", "#155183", "CVODE"),
        (ida, "x", "#AC461B", "IDA"),
    ]:
        x, y = table[slice_, [0, 3]].T
        ax.plot(
            x,
            y,
            marker=marker,
            ls="-" if table is cv else "none",
            lw=1,
            ms=7,
            color=color,
            mfc="white",
            label=label,
        )
    ax.set_xlabel("Scaled central density")
    ax.ticklabel_format(axis="y", useOffset=False, style="plain")
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Scaled gravitational mass")
axes[0].set_title("Full range of densities")
axes[1].set_title("Neighborhood of the largest mass")
axes[0].legend(frameon=False)
fig.savefig("results/turning.png", dpi=200)
