"""Exact conditional models. Run bash conditional/cases.sh from the project.

Each case emits exact arithmetic for five evaluators. Additional SymPy
identities are tested here and separately formulated in Wolfram Language.
"""

import sys
from itertools import combinations, product
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "checks/python"))
from circuit import (
    adj,
    am,
    case,
    det,
    diag,
    eq,
    eye,
    mm,
    ne,
    sm,
    trace,
    verify,
    write_program,
    z,
)


def zero(x):
    if sp.simplify(x) != 0:
        raise ValueError(x)


case("SELECT")
# One occupied rest orbital has two spin states. The pair has energy
# 2m-U. Odd states and the two spectator antiparticle modes have positive cost.
u = sp.symbols("u", nonnegative=True)
a = sp.symbols("a", real=True)
r = sp.sqrt(u)
H = sp.Matrix([[0, 4 * r], [4 * r, 6]])
s = sp.sqrt(9 + 16 * u)
for lam in (3 - s, 3 + s):
    zero((H - lam * sp.eye(2)).det())
v = a * u + u**2 + 3 - s
zero(sp.diff(v, u, 2) - 2 - 64 / s**3)
zero(sp.diff(v, u).subs({u: 1, a: -sp.Rational(2, 5)}))
zero(v.subs({u: 1, a: -sp.Rational(2, 5)}) + sp.Rational(7, 5))
eq(2 * z(4) - 2, 6)
for j, k in [(0, 3), (1, 5)]:
    eq(z(k) * k, 9 + 16 * z(j))
    for e in (3 - k, 3 + k):
        eq(det([[-z(e), 4 * z(j)], [4 * z(j), 6 - z(e)]]), 0)
    eq((z(1) - z(3) / k) / 2, z(j) / 5)
eq(z(3) - z(8) / 3, z(1) / 3)
eq(-z(2) / 5 + 2 - z(8) / 5, 0)
eq(-z(2) / 5 + 1 + 3 - 5, -z(7) / 5)
eq(mm([[0, 4], [4, 6]], [[z(2)], [-z(1)]]), [[-4], [2]])
eq(z(3) * 2 - 4 * 3 + 3 * 2, 0)
eq(z(3) * (-2) + 3 * 2, 0)

phi = sp.symbols("phi", real=True)
zero(sp.expand_complex(sp.re(sp.exp(6 * sp.I * phi))) - sp.cos(6 * phi))
case("HOLONOMY")
# Solve 3x=2x+2y=0 modulo 1 in sixths, then impose 2(x-y)=0.
allowed = [
    (i, j)
    for i, j in product(range(6), repeat=2)
    if (3 * i) % 6 == (2 * i + 2 * j) % 6 == 0
]
for phase, n in [(False, 6), (True, 2)]:
    points = sorted((i, j) for i, j in allowed if not phase or (2 * i - 2 * j) % 6 == 0)
    assert points == sorted(((2 * h) % 6, h % 6) for h in range(0, 6, 6 // n))
    eq(z(len(points)), n)
    eq(z(n) * n * n, len(list(product(points, repeat=3))))
    for i, j in points:
        eq(z(i) - j - ((i - j) // 6) * 6, j)
    # Each assignment on subdivided edges has exactly n^(k-1) lifts.
    for k in range(1, 5):
        counts = [0] * n
        for edges in product(range(n), repeat=k):
            counts[sum(edges) % n] += 1
        for count in counts:
            eq(z(count) * n, n**k)
    # Fourier projection in the integer residue ring.
    for h in range(n):
        eq(z(h) * n - n * h, 0)
        if h:
            ne(h, 0)
        zero(
            sp.simplify(
                sp.expand_complex(
                    sum(sp.exp(2 * sp.pi * sp.I * h * j / n) for j in range(n))
                )
            )
            - (0 if h else n)
        )

case("REPRESENTATION")
# Full direct product with two additional probes retained, including all
# components reversing chirality. The determinant sign labels two components.
for restrict_j, restrict_l, size in [(0, 0, 8), (1, 0, 2), (0, 1, 2), (1, 1, 1)]:
    accepted = 0
    for j, k, l in product(range(4), range(2), range(4)):
        if (j + 2 * k + l) % 4 or (restrict_j and j) or (restrict_l and l):
            continue
        eq(z(j) + 2 * k + l, 4 * ((j + 2 * k + l) // 4))
        accepted += 1
    eq(z(accepted), size)
first = list(product([-1, 1], repeat=2))
second = [(eps, d, k) for eps, d in first for k in range(4) if (-1) ** k == eps * d]
eq(z(len(first)), 4)
eq(z(len(second)), 8)
eq(z(6) + 1 + 1 + 1, 9)
eq(z(6) + 1, 7)
for eps, d, k in second:
    eq(z(eps) * d * (-1) ** k, 1)
    eq(z(eps) * (-1) ** k / d, 1)
eq(2 * z(2), 4)
eq(2 * z(4), 8)

case("MATCH")
# Two Euclidean scattering data separate the pole and its local term.
# Units chosen so the squared mass and the unit squared momentum are 1.
c0, c1, t = sp.symbols("c0 c1 t")
contact, weight = sp.symbols("contact weight")
fit = sp.solve(
    [contact + 3 * weight - c0, contact + 2 * weight - c1], (contact, weight)
)
zero(fit[weight] - (c0 - c1))
zero(fit[contact] - (3 * c1 - 2 * c0))
f0 = z(3155906) / 1000000
f1 = z(4655906) / 1500000
g = f0 - f1
eq(g, z(77953) / 1500000)
eq(3 * f1 - 2 * f0, 3)
eq(3 + g + 2 * g, f0)
eq(3 + g + g, f1)
eq(3 + g + 3 * g - f0, g)
# Reconstruct a finite gradient response from nonzero momentum.
base = z(539819645) / 1000000000 + z(4) / (z(100000) * 100000)
delta = z(416773) / (z(100000) * 100000)
eq(base + 2 * delta, z(539903) / 1000000)
eq(
    z(4) * 640205517 / (z(100000) * 100000) - z(256079) / 1000000,
    z(32068) / (z(100000) * 100000),
)

case("SHELL")
# Exact reduced pairing Hamiltonian, four unblocked orbitals.
# A phase in the form factor is absorbed by a diagonal unitary.
L = 4
for n in range(L + 1):
    basis = list(map(set, combinations(range(L), n)))
    h = [
        [z(n - n) if i == j else z(-int(len(i - j) == 1)) for j in basis] for i in basis
    ]
    for row in h:
        eq(sum(row), [0, -3, -4, -3, 0][n])
    eq(z(n) - n * (L - n + 1), -n * (L - n))
    for b in range(L - n + 1):
        eq(z(n) + z(b) / 2 - n * (L - b - n + 1), -n * (L - n) + z(b) * (n + z(1) / 2))
eq(z(1) - 3, -2)  # one blocked orbital, pair addition relative to that state
eq(z(1) - 4, -3)
eq(z(2) * 3 / 4, z(3) / 2)
eq(z(2) * (4 - 2) / (4 * 3), z(1) / 3)
# The collective response has addition and removal weights 6/4 each.
w = sp.symbols("w")
zero(sp.Rational(3, 2) * (1 / (1 - w) + 1 / (1 + w)) - 3 / (1 - w**2))
p, X, G, D = sp.symbols("p X G D", positive=True)
density = 2 * X * p - G * p * (1 - p)
opt = sp.Rational(1, 2) - X / G
zero(sp.diff(density, p).subs(p, opt))
gap2 = G**2 * opt * (1 - opt)
zero(gap2 + X**2 - G**2 / 4)
zero(density.subs(p, opt) - (gap2 / G + X - G / 2))
zero(
    sp.diff(D**2 / G + X - sp.sqrt(X**2 + D**2), D) / D
    - 2 / G
    + 1 / sp.sqrt(X**2 + D**2)
)
eq(z(1) / 2 - z(1) / 8, z(3) / 8)
eq(16 * z(3) * 5 / 64, z(15) / 4)
eq(z(3) / 8 - 4 * z(3) * 5 / 64, -z(9) / 16)

n0, L0 = sp.symbols("n0 L0", positive=True)
zero(
    2 * X * n0
    - G * n0 * (L0 - n0 + 1) / L0
    - L0 * density.subs(p, n0 / L0)
    + G * n0 / L0
)
zero(density - G * (p - opt) ** 2 + (G / 2 - X) ** 2 / G)
eq(z(1) / 2 + 1 - 3, -z(3) / 2)
case("BAND")
# Constant density of levels on [0,1]. Match a separable kernel to the
# two-body binding before solving the number and gap conditions.
b, p = sp.symbols("b p", positive=True)
mu = p * (1 + b) - b / 2
gap = b * (2 + b) * p * (1 - p)
e0 = p + b / 2
e1 = 1 - p + b / 2
zero(mu**2 + gap - e0**2)
zero((1 - mu) ** 2 + gap - e1**2)
zero(1 - e1 + e0 - 2 * p)
zero((e1 + 1 - mu) * (e0 + mu) / gap - (2 + b) / b)
zeta = sp.symbols("zeta", positive=True)
zero(sp.diff(sp.asinh(zeta / sp.sqrt(D)), zeta) - 1 / sp.sqrt(zeta**2 + D))
zero(sp.diff(sp.sqrt(zeta**2 + D), zeta) - zeta / sp.sqrt(zeta**2 + D))
zero(sp.integrate(1 / (b + 2 * zeta), (zeta, 0, 1)) - sp.log((b + 2) / b) / 2)
zero(sp.diff(2 * mu, p) - 2 * (1 + b))
for j in (1, 2, 4, 6, 7):
    frac = z(j) / 8
    chem = 2 * frac - z(1) / 2
    gap_sq = 3 * frac * (1 - frac)
    eq(chem * chem + gap_sq, (frac + z(1) / 2) * (frac + z(1) / 2))
    eq((1 - chem) * (1 - chem) + gap_sq, (z(3) / 2 - frac) * (z(3) / 2 - frac))
    eq((z(5) / 2 - frac - chem) * (frac + z(1) / 2 + chem), 3 * gap_sq)
    eq(z(1) - (z(3) / 2 - frac) + frac + z(1) / 2, 2 * frac)
eq(2 * z(1) / 4 - z(1) / 2, 0)
eq(z(3) * 1 * 3 / 16, z(9) / 16)

case("POLES")
# A transverse vector displacement mixes with a second oscillator.
B = sp.Matrix([[10, 12], [12, 17]])
zero((B - w**2 * sp.eye(2)).det() - (1 - w**2) * (26 - w**2))
zero(
    ((B - w**2 * sp.eye(2)).inv())[0, 0]
    - sp.Rational(16, 25) / (1 - w**2)
    - sp.Rational(9, 25) / (26 - w**2)
)
for x in (1, 26):
    eq(det([[10 - z(x), 12], [12, 17 - z(x)]]), 0)
eq(z(16) / 25 + z(9) / 25, 1)
eq(z(16) / 25 + z(9) / (25 * 26), z(17) / 26)
for k in (-4, 4):
    eq(25 - z(k) * k + 9 - 18, 0)
    eq(6 * z(k) - 6 * z(k), 0)
zero(25 - w**2 - 6 * sp.I * w + (w - 4 + 3 * sp.I) * (w + 4 + 3 * sp.I))
zero(
    sp.im((1 / (25 - t**2 - 6 * sp.I * t)).subs(t, u))
    - 6 * u / ((25 - u**2) ** 2 + 36 * u**2)
)
# A separately postulated conserved density response distinguishes order of limits.
k, omega = sp.symbols("k omega", positive=True)
chi = 2 * k**2 / (k**2 + omega**2)
zero(sp.limit(sp.limit(chi, omega, 0), k, 0) - 2)
zero(sp.limit(sp.limit(chi, k, 0), omega, 0))
eq(2 * z(3) * 3 / (3 * 3 + 0), 2)
eq(z(0) / (z(3) * 3), 0)
for m in (7323377, 6652613, 3991568, 9893893, 0):
    mass = z(m) / 100000000
    eq(mass * mass - mass * mass, 0)

# Transverse vacuum response if the self-energy has an analytic factor q^2.
s0, pi0 = sp.symbols("s0 pi0", real=True)
inv0 = s0 * (1 + pi0)
zero(inv0.subs(s0, 0))
zero(sp.diff(inv0, s0) - 1 - pi0)
# At the continuum threshold and above, distinguish an isolated root
# from a pole of a prescribed analytic continuation.
zero(sp.limit(1 / (25 - w**2 - 6 * sp.I * w), w, 0) - sp.Rational(1, 25))
case("FRAME")
# Gauge-fixed vierbein and auxiliary directions. Test every component
# of the torsion equation e^a wedge T^b - e^b wedge T^a = 0.
pairs = list(combinations(range(4), 2))


def wedge(i, j, k):
    if len({i, j, k}) < 3:
        return 0
    return (-1) ** sum(x > y for x, y in ((i, j), (i, k), (j, k)))


M = sp.Matrix(
    [
        [
            (
                int(b == c and sorted((a, i, j)) == list(I)) * wedge(a, i, j)
                - int(a == c and sorted((b, i, j)) == list(I)) * wedge(b, i, j)
            )
            for c in range(4)
            for i, j in pairs
        ]
        for a, b in pairs
        for I in combinations(range(4), 3)
    ]
)
assert M.rank() == 24
inv = M.inv()
asreg = lambda A: [[z(int(item.p)) / int(item.q) for item in row] for row in A.tolist()]
eq(mm(asreg(M), asreg(inv)), eye(24))
for x, y in product(range(-1, 2), repeat=2):
    eq((z(x) + y) / 2 + (z(x) - y) / 2, x)
    eq((z(x) + y) / 2 - (z(x) - y) / 2, y)
# Scalar curvature and constant curvature test of the metric equation.
h, Lambda, R, A = sp.symbols("h Lambda R A")
zero(sp.diff(h**2 * (R / h - 2 * Lambda), h).subs(h, 1) - (R - 4 * Lambda))
eq(z(3) - 12 * z(1) / 2 + 3, 0)
eq(z(4) * 3 - 12, 0)
# Pure gauge derivative and a null free higher spin solution.
x, y, time = sp.symbols("x y time", real=True)
for j in range(1, 9):
    f = (x * y + time) ** j
    d = lambda f, v: sp.diff(f, v) - sp.diff(x * y, v) * f
    zero(d(d(f, x), y) - d(d(f, y), x))
    zero(sp.diff((time - x) ** j, time, 2) - sp.diff((time - x) ** j, x, 2))
    eq(z(j) * j - j * j, 0)
eq(mm([[0, 0], [0, 2]], [[1], [0]]), [[0], [0]])

# Variation of the scale factor and lapse in a homogeneous truncation.
A0, v0, N0, w0, f0, b0 = sp.symbols("A0 v0 N0 w0 f0 b0")
lag = -3 * A0 * v0**2 / N0 - Lambda * A0**3 * N0
zero(sp.diff(lag, N0).subs(N0, 1) - A0 * (3 * v0**2 - Lambda * A0**2))
scale_eq = sp.diff(lag, A0) - v0 * sp.diff(lag, v0, A0) - w0 * sp.diff(lag, v0, 2)
zero(scale_eq.subs(N0, 1) - 3 * (v0**2 + 2 * A0 * w0 - Lambda * A0**2))
zero(sp.diff(sp.exp(h * time), time, 2) / sp.exp(h * time) - h**2)
for var in (f0, b0):
    zero(sp.diff((f0**2 + b0**2) / 2, var) - var)
case("AXIALREST")
# Rest-frame Dirac matrix elements on one positive-energy orbital.
# Fock space with a fixed ordering of the two spin modes.
# Positive-energy spinors at rest in the chiral basis.
I2 = sp.eye(2)
g0 = sp.kronecker_product(sp.Matrix([[0, 1], [1, 0]]), I2)
gamma5 = sp.diag(-1, -1, 1, 1)
pauli = [
    sp.Matrix([[0, 1], [1, 0]]),
    sp.Matrix([[0, -sp.I], [sp.I, 0]]),
    sp.diag(1, -1),
]
U = I2.col_join(I2) / sp.sqrt(2)
assert U.H * g0 * g0 * gamma5 * U == sp.zeros(2)
for S in pauli:
    ga = sp.kronecker_product(sp.Matrix([[0, 1], [-1, 0]]), S)
    assert U.H * g0 * ga * gamma5 * U == S
up = [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]]
down = [[0, 0, 1, 0], [0, 0, 0, -1], [0, 0, 0, 0], [0, 0, 0, 0]]
f = mm(adj(up), down)
s1 = am(f, adj(f))
s2i = am(f, sm(-1, adj(f)))
s3 = am(mm(adj(up), up), sm(-1, mm(adj(down), down)))
number = am(mm(adj(up), up), mm(adj(down), down))
for sgn, S in ((1, s1), (-1, s2i), (1, s3)):
    eq(sm(sgn, mm(S, S)), diag([0, 1, 1, 0]))
    for rho, vv in (
        (diag([0, z(1) / 2, z(1) / 2, 0]), 0),
        (diag([z(1) / 2, 0, 0, z(1) / 2]), 1),
    ):
        eq(trace(mm(rho, S)), 0)
        eq(trace(mm(rho, am(number, sm(-sgn, mm(S, S))))), vv)
eq(z(3) * 1, 3)
J, Y, P = sp.symbols("J Y P", nonzero=True)
aux = Y**2 / (6 * P) + J * Y
zero(sp.diff(aux, Y).subs(Y, -3 * P * J))
zero(aux.subs(Y, -3 * P * J) + 3 * P * J**2 / 2)
eq(z(9) / 6 - 3, -z(3) / 2)

case("FLUID")
# Match a cold barotropic contact energy to the scaled stellar system.
n, m, b = sp.symbols("n m b", positive=True)
eps = m * n + b * n**2 / 2
zero(n * sp.diff(eps, n) - eps - b * n**2 / 2)
zero(b * n**2 / 2 - b / (2 * m**2) * (m * n) ** 2)
sig, T, V, X = sp.symbols("sig T V X", positive=True)
xx = sp.sqrt(2) * X
yy = 2 * sp.sqrt(2) * sig * V
zz = sig * T
zero(xx**2 * zz * (1 + zz) / (2 * sig) - X**2 * T * (1 + sig * T))
zero(
    -(sp.Rational(1, 2) + zz)
    * (yy + xx**3 * zz**2)
    / (xx * (xx - 2 * yy))
    * sp.sqrt(2)
    / sig
    + (1 + 2 * sig * T) * (V + sig * X**3 * T**2) / (X**2 * (1 - 4 * sig * V / X))
)
eq(z(2) / (2 * 1 * 1), 1)
eq(10 * z(356169287) / 100000000, z(356169287) / 10000000)
eq(10 * z(338673161) / 100000000, z(338673161) / 10000000)
eq(10 * z(450052324) / 1000000000, z(450052324) / 100000000)
# Stable positive oscillator energy and exact spectrum of the assumed quadratic modes.
q, p, lam, nu = sp.symbols("q p lam nu")
energy = (p * p + nu**2 * q * q) / 2 + lam * q**4 / 4
zero(sp.diff(energy, q) * p - sp.diff(energy, p) * (nu**2 * q + lam * q**3))
for j in range(6):
    eq(z(3) * (2 * j + 1) / 2 + z(3) / 2, 3 * (j + 1))
eq(z(1) * 3 * 4, 12)

# For an assumed compact equal-frequency mode pair, the harmonic part
# of the energy bounds both amplitudes for nonnegative quartic coupling.
zero(energy - (p**2 + nu**2 * q**2) / 2 - lam * q**4 / 4)
case("HISTORY")
# A neutral population of opposite hidden charges is produced by decays.
# Work in units of 1e-10 for the total yield and normalize scale factor to 1 at injection.
x, tau = sp.symbols("x tau", positive=True)
yieldx = 8 / (2 - 1 / x)
zero(sp.diff(yieldx, x) + yieldx**2 / (8 * x**2))
zero(sp.limit(yieldx, x, sp.oo) - 4)
zero(sp.diff(4 * sp.exp(-tau), tau) + 4 * sp.exp(-tau))
zero(2 * 4 * (1 - sp.exp(-tau)) + 2 * 4 * sp.exp(-tau) - 8)
for j in range(1, 9):
    eq(z(8) * j / (2 * j - 1), z(8) / (2 - z(1) / j))
eq(z(4) - 4, 0)
# Number density n=sY, entropy density scales as x^-3, H scales as x^-2.
s0, H0, rate = sp.symbols("s0 H0 rate", positive=True)
zero((s0 / x**3) * rate / (H0 / x**2 * x) - s0 * rate / (H0 * x**2))
zero(sp.limit(4 * sp.exp(-tau), tau, sp.oo))
eq(z(1250000000) * 8, z(100000) * 100000)
eq(3000 * z(4) / 100000, z(12) / 100)
eq((3000 * z(4) / 100000 - z(12) / 100) / (z(12) / 10000), 0)
eq(8 * z(1) / (7 * 16), z(1) / 14)
eq((z(3046) / 1000 + z(1) / 14 - z(299) / 100) / (z(17) / 100), z(446) / 595)
eq((z(3046) / 1000 + z(8) / 7 - z(299) / 100) / (z(17) / 100), z(4196) / 595)
# Elastic isotropic differential cross section 1/(16 pi) in area units.
u = sp.symbols("u")
zero(2 * sp.pi * sp.integrate((1 - u) / (16 * sp.pi), (u, -1, 1)) - sp.Rational(1, 4))
eq(2 * z(2) / 16, z(1) / 4)

case("VACUUM")
# Use integer powers of ten to stay within signed 32-bit program literals.
cut = z(1000000) * 1000000 * 1000
loop = -z(45814349) / (z(1000000) * 100000)
shift = (z(134736) * 1000000 + 837105) / cut
eq(loop + shift, -(z(323406) * 1000000 + 652895) / cut)
eq(loop + shift + z(1) / 2000, (z(176593) * 1000000 + 347105) / cut)
rho, constant, L4, offset, aim = sp.symbols("rho constant L4 offset aim")
zero(sp.solve(sp.Eq(rho * L4 + constant, aim), constant)[0] - (aim - rho * L4))
zero((rho + offset) * L4 + (constant - offset * L4) - (rho * L4 + constant))
eq(z(22404) * 22404, 501939216)
metric = diag([1, -1, -1, -1])
for val in (-1, 1):
    eq(mm(metric, sm(z(val), metric)), sm(val, eye(4)))
    eq(sm(z(val), metric)[1][1], -val)
case("TRANSPORT")
# An oriented plaquette. Link phase exponents transform by target minus
# source. The plaquette sum is invariant. Check generating transformations
# and every phase label in the clock and shift algebra.
for n in (2, 6):
    for node in range(4):
        shifts = [int((i + 1) % 4 == node) - int(i == node) for i in range(4)]
        eq(sum(z(t) for t in shifts), 0)
        for i, shift in enumerate(shifts):
            eq(z(shift) + int(i == node), int((i + 1) % 4 == node))
    clock = sp.diag(*[sp.exp(2 * sp.pi * sp.I * j / n) for j in range(n)])
    shift = sp.Matrix(n, n, lambda i, j, n=n: int(i == (j + 1) % n))
    root = clock[1, 1]
    for e in clock * shift - root * shift * clock:
        zero(e)
    for j in range(n):
        eq(z((j + 1) % n) - j - 1, -n * int(j == n - 1))
    proj = sp.ones(n) / n
    assert proj * proj == proj and shift * proj == proj and proj.rank() == 1
    reg = [[z(1) / n for _ in range(n)] for _ in range(n)]
    eq(mm(reg, reg), reg)
    eq(trace(reg), 1)
    # Cycle with four edges, independent gauge choices at three vertices.
    orbits = [0] * n
    for labels in product(range(n), repeat=4):
        orbits[sum(labels) % n] += 1
    for count in orbits:
        eq(z(count), n**3)
# Four fermionic modes. Count the on-site interaction by distinct pairs.
for j in range(5):
    eq(z(j) * (j - 1) / 2, len(list(combinations(range(j), 2))))
    eq(2 * z(j) + 3 * z(j) * (j - 1) / 2, [0, 2, 7, 15, 26][j])
# Factorized hopping, and convergence for any fixed real wave vector.
theta, k1 = sp.symbols("theta k1", real=True)
eps = sp.symbols("eps", positive=True)
unit = sp.exp(sp.I * theta)
zero(sp.expand_complex((1 - unit) * (1 - sp.conjugate(unit))) - 2 * (1 - sp.cos(theta)))
zero(sp.limit(2 * (1 - sp.cos(eps * k1)) / eps**2, eps, 0) - k1**2)
for a, b in product(range(-2, 3), repeat=2):
    eq((z(a) - b) * (z(a) - b), z(a) * a + z(b) * b - 2 * z(a) * b)
write_program()
verify("build/program.txt")
