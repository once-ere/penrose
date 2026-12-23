"""Compare both momentum meshes. Each column has the same physical units
after setting the cutoff to one. Output retains the larger error estimate."""

from pathlib import Path

import numpy as np
from benchmark import NAMES

records = []
for lang in ("python", "rust", "c", "javascript", "wolfram"):
    source = Path("build/values-" + lang + ".txt").read_text()
    table = np.loadtxt(source.replace("*^", "e").splitlines())
    if not (
        table.shape == (2, len(NAMES) + 1)
        and np.array_equal(table[:, 0], [16384, 65536])
        and np.isfinite(table).all()
    ):
        raise ValueError(lang)
    records.append(table[:, 1:])
a = np.array(records)
spread = np.ptp(a, axis=0)
diff = np.abs(a[:, 1] - a[:, 0]).max(axis=0)
if spread[0].max() > 2.0e-7 or spread[1].max() > 2.0e-8 or diff.max() > 2.0e-7:
    raise ValueError((spread, diff))
print("quantity\tfine_python\tfine_spread\tmax_mesh_change")
for name, x, err, change in zip(NAMES, a[0, 1], spread[1], diff, strict=True):
    print(f"{name}\t{x:.13g}\t{err:.4g}\t{change:.4g}")
