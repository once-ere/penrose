"""Compare Coulomb, bound-state and variational energies in cutoff units.

The first method enforces a finite Dirichlet boundary. The second uses
asymptotic matching. Neither comparison requires a different ODE solver.
"""

import csv
import shutil
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties


def read(suffix):
    path = Path("build/bind" + suffix + ".txt")
    data = np.loadtxt(path.read_text().replace("*^", "e").splitlines())
    if data.shape != (12, 5) or not np.isfinite(data).all():
        raise ValueError("Incomplete solution table")
    return data.reshape(3, 4, 5)


def verify(cv, ida, trial):
    for a in (cv, ida):
        if (
            not (a[:, :, 0] == np.array([0, 3.125, 6.25])[:, None]).all()
            or not (a[:, :, 1] == [8, 10, 12, 14]).all()
            or abs(a[:, :, 4]).max() > 1e-6
            or abs(a[0, -1, 2] + 1) > 2e-8
            or abs(a[:, -1, 3] - a[:, -2, 3]).max() > 2e-12
        ):
            raise ValueError("Boundary control failed")
    if abs(cv[:, -1, 3] - ida[:, -1, 3]).max() > 5e-13:
        raise ValueError("Radial methods disagree")
    if abs(ida[:, -1, 3] - trial).max() > 2e-11:
        raise ValueError("Independent matrix calculation disagrees")
    if not all(round(a[2, -1, 3] * 1e5, 4) == -1.4295 for a in (cv, ida)):
        raise ValueError("Reported digits differ")
    if not (ida[0, -1, 3] < ida[1, -1, 3] < ida[2, -1, 3]):
        raise ValueError("Repulsion sensitivity test failed")


def draw(cv, ida, trial):
    font = FontProperties(fname="../notebooks/fonts/SourceCodePro-Regular.otf", size=9)
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(8.3, 3.8), layout="constrained", gridspec_kw={"wspace": 0.1}
    )
    colors = ["#174d75", "#087361", "#b84814"]
    for i, (name, color) in enumerate(zip(["0", "3.125", "6.25"], colors, strict=True)):
        left.plot(
            cv[i, :, 1], abs(cv[i, :, 3] - ida[i, :, 3]), "o-", color=color, label=name
        )
    left.set_yscale("log")
    left.set_xticks([8, 10, 12, 14])
    left.set_title("A   Difference between methods", fontproperties=font)
    left.set_xlabel("Outer radius in Bohr radii", fontproperties=font)
    left.set_ylabel("Absolute energy difference", fontproperties=font)
    left.legend(prop=font, frameon=False)
    x = cv[:, 0, 0]
    right.plot(
        x, 1e5 * trial, "D", ms=10, mfc="none", mec=colors[2], label="Basis or Coulomb"
    )
    right.plot(x, 1e5 * cv[:, -1, 3], "o", ms=6, color=colors[0], label="CVODE")
    right.plot(x, 1e5 * ida[:, -1, 3], "+", ms=12, color=colors[1], label="IDA")
    right.set_xticks(x)
    right.set_title("B   Binding at radius 14", fontproperties=font)
    right.set_xlabel("Repulsion coefficient", fontproperties=font)
    right.set_ylabel("Energy times 100,000", fontproperties=font)
    right.margins(x=0.14, y=0.14)
    right.legend(prop=font, frameon=False, loc="lower right")
    for ax in (left, right):
        ax.grid(color="#e1ebef")
        ax.set_axisbelow(True)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set_fontproperties(font)
    fig.savefig("results/binding.png", dpi=215)


if __name__ == "__main__":
    with Path("results/numeric.tsv").open() as f:
        rows = {
            r["quantity"]: float(r["fine_python"])
            for r in csv.DictReader(f, delimiter="\t")
        }
    trial = np.array([rows[k] for k in ("E_Coulomb", "weaker16", "binding16")])
    cv, ida = read("cv"), read("ida")
    verify(cv, ida, trial)
    # A displaced energy must cause rejection before accepting either table.
    wrong = cv.copy()
    wrong[2, :, 3] += 1e-7
    try:
        verify(wrong, ida, trial)
    except ValueError:
        pass
    else:
        raise RuntimeError("Corrupted energy accepted")
    for name in ("bindcv.txt", "bindida.txt"):
        shutil.copyfile("build/" + name, "results/" + name)
    draw(cv, ida, trial)
    print(
        "BINDING verified at three repulsion coefficients and four radii. Deliberately displaced energies rejected."
    )
    print(
        "Largest energy difference at radius 14",
        abs(cv[:, -1, 3] - ida[:, -1, 3]).max(),
    )
