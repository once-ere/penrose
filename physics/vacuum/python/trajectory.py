"""VD06. Reconstruct the equations from the retained samples, without integrating."""
import csv
from pathlib import Path
import numpy as np

base = Path("results")
initial = {
    "isolated": (.25, 1/3, .2, -.125), "damped": (.25, 1/3, .2, -.125),
    "seed": (.0001, .0002, 0., 0.), "opposite": (-1.5, .5, -.25, .25),
    "origin": (0.,)*4, "onlyPhi": (.25, 0., 0., 0.),
    "onlySigma": (0., 1/3, 0., 0.), "exact": (np.sqrt(2), 1., 0., 0.)
}


def check(name, record):
    # Use the scalar weights as rows. The spatial charge currents enter
    # the two gauge equations through the transpose of this same matrix.
    data = np.loadtxt(base / (name + ".csv"), skiprows=1, delimiter=",")
    end = 6 if name == "exact" else 48
    gamma = int(name not in ("isolated", "exact"))
    assert int(record["gamma"]) == gamma and int(record["end"]) == end
    assert data.shape == (40*end+1, 11) and np.isfinite(data).all()
    t, z, rate, loss, e = data[:, 0], data[:, 1:5], data[:, 5:9], data[:, 9], data[:, 10]
    np.testing.assert_allclose(t, np.arange(len(t))/40, atol=1e-13, rtol=0)
    np.testing.assert_allclose(data[0, 1:10], [*initial[name], 0, 0, 0, 0, 0], atol=1e-13)
    charges = np.array([[3., 0.], [2., 2.]])/2
    r, h = z[:, :2], z[:, 2:] @ charges.T
    force = np.column_stack((r*(1-r*r-h*h), -(r*r*h) @ charges))
    speed2 = (rate**2).sum(axis=1)
    energy = speed2/2+((r*r-1)**2/4+(r*h)**2/2).sum(axis=1)
    assert abs(energy-e).max() < 1e-13
    balance = abs(energy+loss-energy[0]).max()
    assert abs(float(record["balance"])-balance) < 1e-13 and balance < 1e-6
    assert 0 <= float(record["refinement"]) < 1e-4
    # Sixth order centered differentiation of all nine dependent variables.
    f = data[:, 1:10]
    derivative = (f[6:]-9*f[5:-1]+45*f[4:-2]-45*f[2:-4]+9*f[1:-5]-f[:-6])*(40/60)
    rhs = np.column_stack((rate, force-gamma*rate, gamma*speed2))
    residual = abs(rhs[3:-3]-derivative).max()
    assert residual < 1e-5 and np.diff(loss).min() >= -1e-10
    if name == "exact":
        exact = np.sqrt(2)/np.cosh(t)
        error = abs(r[:, 0]-exact).max()
        assert error < 1e-6
        print("VD06 exact amplitude maximum error", error)
    if name in ("damped", "opposite", "seed"):
        assert abs(r[-1]-np.sign(r[0])).max() < 1e-7 and e[-1] < 1e-14
        assert np.all(r*r[0] > 0)
    if name in ("onlyPhi", "origin", "onlySigma"):
        # The identically absent scalars and gauge modes remain zero.
        assert np.all(z[:, np.array(initial[name]) == 0] == 0)
        assert abs(e[-1]-(.5 if name == "origin" else .25)) < 1e-12
    below = t[e < .25-1e-8]
    print("VD06", name, len(t), "residual", f"{residual:.6g}", "balance", f"{balance:.6g}",
          "first below", below[0] if below.size else "none", "final", *z[-1], e[-1])


if __name__ == "__main__":
    assert __debug__, "Assertions required"
    with (base/"precision.csv").open() as source:
        records = list(csv.DictReader(source))
    assert [row["case"] for row in records] == list(initial)
    for row in records:
        check(row["case"], row)
