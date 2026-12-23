"""Compare two formulations of the stationary radial boundary problem."""

import shutil
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FormatStrFormatter


def read(suffix):
    p = Path("build/radius" + suffix + ".txt")
    data = np.array(
        [
            list(map(float, line.replace("*^", "e").split()))
            for line in p.read_text().splitlines()
        ]
    )
    if (
        data.shape != (5, 6)
        or not np.isfinite(data).all()
        or list(data[:, 0]) != [10, 12, 14, 16, 18]
        or abs(data[:, 2]).max() > 1e-6
        or abs(data[-2, 5] - data[-1, 5]) > 4e-6
        or abs(data[-1, 5] - 9.948) < 0.0005
        or abs(data[:, 3] * data[:, 4] / 2 - data[:, 5]).max() > 1e-9
    ):
        raise ValueError(suffix)
    return data


cv, ida = map(read, ["cv", "ida"])
difference = abs(cv - ida).max(axis=0)
if difference[1] > 1e-9 or max(difference[3:]) > 3e-7:
    raise ValueError(difference)
for name in ["radiuscv.txt", "radiusida.txt"]:
    shutil.copyfile("build/" + name, "results/" + name)

# A magnified scale distinguishes the computation from the reported value.
font = FontProperties(fname="../notebooks/fonts/SourceCodePro-Regular.otf", size=9)
fig, axes = plt.subplots(
    1, 2, figsize=(8.2, 3.9), layout="constrained", gridspec_kw={"wspace": 0.10}
)
for ax, i, title in zip(
    axes, [0, 2], ["All boundaries", "Last three boundaries"], strict=True
):
    ax.axhline(9.948, color="#b45022", ls="--", label="Printed 9.948")
    ax.plot(cv[i:, 0], cv[i:, 5], "o-", color="#0a4977", ms=9, label="CVODE")
    ax.plot(ida[i:, 0], ida[i:, 5], "x", color="white", mew=1.5, ms=6)
    ax.plot(ida[i:, 0], ida[i:, 5], "+", color="#0f886c", ms=14, mew=1.25, label="IDA")
    ax.set_title(title, fontproperties=font)
    ax.set_xticks(cv[i:, 0])
    ax.set_xlabel("Outer radius in units of a", fontproperties=font)
    ax.yaxis.set_major_formatter(FormatStrFormatter("%.3f" if i == 0 else "%.4f"))
    ax.grid(color="#e0eaf0")
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontproperties(font)
axes[0].set_ylabel("Dimensionless mass-radius product", fontproperties=font)
axes[0].legend(frameon=False, prop=font, loc="lower right")
fig.savefig("results/radius.png", dpi=235)
print("RADIUS largest absolute differences by column", difference)
