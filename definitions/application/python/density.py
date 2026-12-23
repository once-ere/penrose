"""Redraw the 28 November illustration from its supplied four power laws.

The original dark_dilution plot uses 61 evenly spaced values from 0.4 to 1,
with powers 0, -3, -4 and -6. These are illustrative curves, not a fit.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

base = Path(__file__).resolve().parents[1]
font = FontProperties(
    fname=base.parents[1] / "notebooks/fonts/SourceCodePro-Regular.otf", size=10
)
fig, ax = plt.subplots(figsize=(7, 4.4), layout="constrained")
x = [(40 + i) / 100 for i in range(61)]
for p, label, color, style in [
    (0, "Constant vacuum", "#134365", "-"),
    (-3, "Cold matter", "#127665", "--"),
    (-4, "Radiation", "#805387", ":"),
    (-6, "Rolling orientation", "#b64e21", "-."),
]:
    ax.plot(x, [v**p for v in x], label=label, color=color, lw=2, ls=style)
ax.set(yscale="log", xlim=(0.4, 1), ylim=(0.75, 300))
ax.set_xlabel("Scale factor relative to today", fontproperties=font)
ax.set_ylabel("Energy density relative to today", fontproperties=font)
ax.set_yticks([1, 3, 10, 30, 100, 300], ["1", "3", "10", "30", "100", "300"])
for label in ax.get_xticklabels() + ax.get_yticklabels():
    label.set_fontproperties(font)
ax.grid(color="#dfebef")
ax.legend(prop=font, frameon=False, loc="upper right")
fig.savefig(base / "density.png", dpi=220)
