"""Reject inconsistent energy bounds and display independent shooting results."""

from pathlib import Path
from shutil import copyfile

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties


def read(path):
    return np.loadtxt(Path(path).read_text().replace("*^", "e").splitlines())


def compare(initial, independent):
    if initial.shape != (2, 2) or not np.array_equal(initial, independent):
        raise ValueError("Independent rational bounds disagree")
    if not np.all(initial[:, 0] < initial[:, 1]):
        raise ValueError("Nonpositive interval width")
    # Endpoints and the interior round identically to the published precision.
    if not np.all(np.rint(initial / 1000) == np.array([[-14526], [-14295]])):
        raise ValueError("The interval crosses a rounding boundary")


limits = read("build/intervals.txt")
exact = read("build/intervals-wolfram.txt")
compare(limits, exact)
bad = limits.copy()
bad[0, 0] += 1
try:
    compare(bad, exact)
except ValueError:
    print(
        "ENCLOSURE A change of one unit in the final integer lower bound was rejected."
    )
else:
    raise ValueError("The comparison accepted a displaced endpoint")
files = [
    "enclosure-" + lang + ".txt"
    for lang in ["python", "wolfram", "rust", "c", "javascript"]
]
raw = np.stack([read("build/" + f) for f in files])
if (
    raw.shape != (5, 4, 5)
    or not np.isfinite(raw).all()
    or np.ptp(raw, axis=0).max() > 5e-11
):
    raise ValueError("Trial moment comparison")
print(
    "ENCLOSURE Maximum absolute difference between the five implementations",
    np.ptp(raw, axis=0).max(),
)
for f in files + ["intervals.txt", "intervals-wolfram.txt", "trial.txt"]:
    copyfile("build/" + f, "results/" + f)
cv = read("results/bindcv.txt")
ida = read("results/bindida.txt")
fig, axes = plt.subplots(
    1, 2, figsize=(8.4, 3.35), layout="constrained", gridspec_kw={"wspace": 0.075}
)
font = FontProperties(fname="../notebooks/fonts/SourceCodePro-Regular.otf", size=9)
for beta, ax, (lo, hi) in zip([3.125, 6.25], axes, limits, strict=True):
    center = (hi + lo) / 2
    ax.axhspan(lo - center, hi - center, color="#d1e7e4", label="Analytical bounds")
    for table, label, marker, col in [
        (cv, "CVODE", "o", "#144969"),
        (ida, "IDA", "x", "#a54714"),
    ]:
        rows = table[table[:, 0] == beta]
        y = rows[:, 3] * 1e12
        if not lo <= y[-1] <= hi or not np.array_equal(rows[:, 1], [8, 10, 12, 14]):
            raise ValueError("Independent radial estimates")
        ax.plot(
            rows[:, 1],
            y - center,
            color=col,
            marker=marker,
            ms=6,
            mfc="white",
            lw=1.3,
            label=label,
        )
    ax.set_title(f"Repulsion coefficient {beta:g}", fontproperties=font)
    ax.set_xticks([8, 10, 12, 14])
    ax.set_xlabel("Dimensionless outer radius", fontproperties=font)
    # A linear scale near the bound preserves the sign of small offsets.
    ax.set_yscale("symlog", linthresh=3)
    ax.set_ylim(-4, 3500)
    ticks = [-3, 0, 3, 10, 100, 1000]
    ax.set_yticks(ticks, labels=[str(i) for i in ticks])
    ax.minorticks_off()
    ax.grid(color="#d6dee4", alpha=0.8)
    ax.set_axisbelow(True)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontproperties(font)
axes[0].set_ylabel("Energy offset ($10^{-12}$ cutoff units)", fontproperties=font)
axes[0].legend(prop=font, loc="upper right", frameon=False)
fig.savefig("results/enclosure.png", dpi=230)
print(
    "ENCLOSURE Both radial estimates at radius 14 lie inside the analytical bounds for each positive repulsion."
)
