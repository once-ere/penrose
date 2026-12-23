"""Plot the closed forms only after comparing their values to other expressions."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import fontManager

home = Path(__file__).resolve().parents[1]
fontManager.addfont(home.parent / "notebooks/fonts/SourceCodePro-Regular.otf")
plt.rcParams.update(
    {
        "font.family": "Source Code Pro",
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)
blue, red, green = "#155183", "#a93d14", "#00695c"


def check(a, b):
    np.testing.assert_allclose(a, b, rtol=3e-12, atol=3e-12)


def panels():
    return plt.subplots(1, 2, figsize=(8.7, 3.35), layout="constrained")


def save(fig, name):
    fig.savefig(home / f"results/{name}.png", dpi=195)
    plt.close(fig)
    print("Checked plotted values for", name)


fig, (a, b) = panels()
r = np.linspace(0, 1.55, 311)
low = np.linalg.eigvalsh(np.array([[[0, 4 * x], [4 * x, 6]] for x in r]))[:, 0]
check(low, 3 - np.sqrt(9 + 16 * r * r))
for alpha, c, s in [(3, blue, "3"), (-0.4, red, "−2/5")]:
    val = alpha * r * r + r**4 + low
    a.plot(r, val, c=c, label="a = " + s)
    j = np.argmin(val)
    a.scatter(r[j], val[j], color=c, clip_on=False)
    check(r[j], 0 if alpha == 3 else 1)
a.set(
    xlabel="Pair amplitude",
    ylabel="Energy per orbital",
    title="Minimum over the phase",
    xlim=(0, 1.55),
    ylim=(-2, 6),
)
a.legend(frameon=False)
for n, marker, c in [(6, "o", blue), (2, "x", red)]:
    t = 2 * np.pi * np.arange(n) / n
    check(np.exp(1j * n * t), np.ones(n))
    b.scatter(
        np.cos(t),
        np.sin(t),
        marker=marker,
        c=c,
        s=115 if n == 6 else 45,
        label=f"Order {n}",
        zorder=3,
    )
t = np.linspace(0, 2 * np.pi, 241)
b.plot(np.cos(t), np.sin(t), c="#b0bdc2", lw=0.8)
b.set(
    aspect="equal",
    xlabel="Real part",
    ylabel="Imaginary part",
    title="Allowed transport phases",
    xlim=(-1.2, 1.2),
    ylim=(-1.2, 1.2),
)
b.legend(frameon=False, fontsize=8, loc="center")
save(fig, "phases")

fig, (a, b) = panels()
fill = np.linspace(0.001, 0.999, 999)
mu = 2 * fill - 0.5
D = np.sqrt(3 * fill * (1 - fill))
check(1 - np.hypot(1 - mu, D) + np.hypot(mu, D), 2 * fill)
check(np.arcsinh((1 - mu) / D) + np.arcsinh(mu / D), np.log(3))
a.plot(fill, mu, c=blue, label="Chemical potential")
a.plot(fill, D, c=green, label="Gap")
a.axhline(0, lw=0.7, c="0.45")
a.scatter(0.25, 0, c=blue)
a.set(
    xlabel="Occupation per spin",
    ylabel="Energy in band widths",
    title="Binding energy of one band width",
)
a.legend(frameon=False, fontsize=8, loc="upper left")
w = np.linspace(0, 13, 521)
response = 1 / (25 - w * w - 6j * w)
check(response.imag, 6 * w / ((25 - w * w) ** 2 + 36 * w * w))
b.plot(w, response.imag, c=red)
b.set(
    xlabel="Real frequency",
    ylabel="Imaginary part of response",
    title="Damped amplitude response",
)
save(fig, "medium")

fig, (a, b) = panels()
x = np.geomspace(1, 200, 301)
y = 8 / (2 - 1 / x)
check(1 / y, 1 / 8 + (x - 1) / (8 * x))
a.semilogx(x, y, c=green)
a.axhline(4, c=blue, ls="--", lw=1, label="Limiting yield")
a.set(
    xlabel="Scale factor relative to injection",
    ylabel="Total yield in units of 1e−10",
    title="Annihilation after production",
)
a.legend(frameon=False)
ratio = np.linspace(0, 1, 201)
residual = (3.046 + 8 * ratio**4 / 7 - 2.99) / 0.17
check(residual, (196 + 4000 * ratio**4) / 595)
b.plot(ratio, residual, c=blue)
b.axhline(1, c="0.5", lw=0.8, ls="--")
b.scatter([0.5, 1], [446 / 595, 4196 / 595], c=red, clip_on=False)
b.set(
    xlabel="Temperature ratio",
    ylabel="Residual in standard deviations",
    title="One radiation parameter",
)
save(fig, "history")

fig, (a, b) = panels()
s = np.linspace(0, 6, 241)
c = 77953 / 1500000
A = 3 + c * (1 + 2 / (1 + s))
check(A, 3.155906 - 2 * c * s / (1 + s))
a.plot(s, A, c=blue)
a.scatter([0, 1], [3.155906, 4655906 / 1500000], c=red)
a.axhline(3 + c, color="0.5", lw=0.9, ls="--")
a.set(
    xlabel="Squared momentum in mass units",
    ylabel="Scattering amplitude",
    title="Two matching data",
)
offset = np.linspace(0, 0.0006, 301)
value = -0.00045814349 + 0.000134736837105 + offset
check(value, offset - 0.000323406652895)
b.plot(1e4 * offset, 1e4 * value, c=green)
b.axhline(0, c="0.5", lw=0.9)
b.scatter([0, 5], 1e4 * value[[0, 250]], c=red)
b.set(
    xlabel="Added coefficient × 10000",
    ylabel="Net coefficient × 10000",
    title="Gravitational vacuum term",
)
save(fig, "matching")
