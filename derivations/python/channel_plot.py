"""Independent static quadrature and plots of the earlier shell response.

Resolve the scale of the repulsive terms by integrating in their own
dimensionless radius. No time evolution or numerical derivatives enter.
"""


import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties


def calculate(n):
    z, w = np.polynomial.legendre.leggauss(n)
    t = (1 + z) / 2
    d = 9 / 40
    en = np.hypot(t, d)
    density = 500 / np.pi**2
    temporal = density * d**2 * np.dot(w / 2, en**-3) / 2
    spatial = density * (4 / 5) ** 2 * d**4 * np.dot(w / 2, en**-5) / 4
    response = np.sqrt([temporal, spatial])[:, None] * np.array([0.02, 0.02, 0, 0.03])
    # Direct subtraction against the known integral of 1/en.
    fractions = np.linspace(0, 0.995, 200)
    denominator = 4 * en**2 - (2 * d * fractions[:, None]) ** 2
    direct = np.log(9) - (4 * t**2 / (en * denominator)) @ (w / 2)
    positive = ((2 * d) ** 2 * (1 - fractions[:, None] ** 2) / (en * denominator)) @ (
        w / 2
    )
    if not np.all(direct > 0) or max(abs(positive - direct)) > 1e-10:
        raise ValueError("Response identity")
    alpha = 0.02**2 / (16 * np.pi)
    unit = 15 * alpha**2 / 4
    ranges = 2 * response[0, [0, 3]] / (15 * alpha)
    # Use a finite change of variables u=(2+range)*r, then t=u/(1+u).
    u = t / (1 - t)
    factor = np.dot(w / 2, 8 * u * np.exp(-u) / (1 - t) ** 2)
    correction = np.dot([2, 2.25], factor / (2 + ranges) ** 2)
    if not (min(ranges) > 1000 and 0 < correction < 34 / 1002**2):
        raise ValueError("Variational energy bound")
    return response, fractions, direct, unit, ranges, correction


coarse = calculate(128)
fine = calculate(256)
for a, b in zip(coarse, fine, strict=True):
    np.testing.assert_allclose(a, b, atol=2.0e-14, rtol=2.0e-10)
response, fractions, direct, unit, ranges, correction = fine
# Compare to the Wolfram integrals by parsing the actual program output.
symbolic = np.loadtxt("build/channels/build/reference.txt")
np.testing.assert_allclose(
    symbolic, np.r_[response.ravel(), unit, ranges, correction], rtol=2.0e-12, atol=0
)
print("SHELLMASS independent quadrature, temporal then spatial", *response.ravel())
print("THRESHOLD minimum on 200 frequency samples", direct.min())
print(
    "BOUND Coulomb energy unit, two dimensionless decay rates and correction",
    unit,
    *ranges,
    correction,
)
font = FontProperties(fname="../notebooks/fonts/SourceCodePro-Regular.otf", size=9)
fig, (left, right) = plt.subplots(
    1, 2, figsize=(8.35, 3.35), layout="constrained", gridspec_kw={"wspace": 0.1}
)
left.plot(fractions, direct, color="#14577b", lw=2)
left.set(xlim=(0, 1), ylim=(0, 1.03))
left.set_xlabel("Frequency / pair threshold", fontproperties=font)
left.set_ylabel("Inverse response / (2D)", fontproperties=font)
# Plot r V(r)/alpha using the first temporal mass for the distance scale.
y = np.linspace(0, 6, 301)
repulsion = 2 * np.exp(-y) + 2.25 * np.exp(-1.5 * y)
right.plot(y, repulsion - 1, label="Unscreened third vector", color="#14577b", lw=2)
right.plot(
    y,
    repulsion - np.exp(-y),
    label="Equal isospin screening",
    color="#a54819",
    ls="--",
    lw=2,
)
right.axhline(0, color="#345060", lw=0.7)
right.set(xlim=(0, 6), ylim=(-1.2, 4.25))
right.set_xlabel("Separation × first temporal mass", fontproperties=font)
right.set_ylabel("Separation × potential / attraction", fontproperties=font)
right.legend(prop=font, frameon=False, loc="upper right")
for ax in (left, right):
    ax.set_axisbelow(True)
    ax.grid(color="#dce5eb")
    for tick in ax.get_xticklabels() + ax.get_yticklabels():
        tick.set_fontproperties(font)
fig.savefig("results/channels.png", dpi=225)
