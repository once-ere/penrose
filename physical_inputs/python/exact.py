"""Compile exact rational cases and test general expressions independently.

Run from the scratch directory created by exact.sh. The same numbered
program is evaluated in all five languages. SymPy checks continuous
identities as well. No result is inferred from agreement on a grid alone.
"""

import sys
from itertools import product
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "checks/python"))
from circuit import (
    Z,
    am,
    case,
    column,
    diag,
    dm,
    eq,
    eye,
    lit,
    mm,
    sm,
    tensor,
    trace,
    verify,
    write_program,
    z,
)


def zero(expr):
    if sp.simplify(expr) != 0:
        raise ArithmeticError(expr)


i = Z(0, lit(1))
p = [[[0, 1], [1, 0]], [[0, -i], [i, 0]], diag([1, -1])]
case("LINK")
# Opposite fermion pairs require link flux 2. The empty state carries 0.
for occupation, flux in product((0, 1), range(6)):
    eq(
        int((2 * occupation - flux) % 6 == 0 and (flux - 2 * occupation) % 6 == 0),
        int(flux == 2 * occupation),
    )
for cost, v, e, prob in [(3, [2, 1], -1, 1), (-3, [1, 2], -4, 4)]:
    mat = [[0, -2], [-2, cost]]
    eq(mm(mat, column(v)), sm(e, column(v)))
    eq(v[1] ** 2, prob)
    eq(v[0] ** 2 + v[1] ** 2, 5)
    eq((cost - e) - e, 5)
# Site phases in Z3 and oriented links in Z6. The gauge invariant
# difference is n+right-left modulo three. Compare the full orbit.
for a, b, n, g, h in product(range(3), range(3), range(6), range(6), range(6)):
    eq(((n + g - h) % 6 + (b + h) % 3 - (a + g) % 3) % 3, (n + b - a) % 3)
# Convolution on the three residues, with a factor two for the two lifts.
for t in [1, 4, 10]:
    row = [z(1), z(0), z(0)]
    for length in range(1, 7):
        row = [2 * (t * row[j] + row[j - 1] + row[j - 2]) for j in range(3)]
        eq(row[1], row[2])
        eq(sum(row), (2 * (t + 2)) ** length)
        eq(row[0] - row[1], (2 * (t - 1)) ** length)
u = sp.symbols("u", positive=True)
for power, target in [(1, sp.exp(-1)), (2, 1)]:
    zero(sp.limit((1 - 1 / u**power) ** u, u, sp.oo) - target)
zero(sp.limit(sp.Rational(1, 2) ** u, u, sp.oo))

case("CENTRE")
# In the kernel of the doublet, central phases are fourth roots of unity.
# Add a pure number character, a pure spin fundamental, or both.
for tests, expected in [((), 8), ((2,), 2), ((0,), 2), ((0, 2), 1)]:
    count = z(0)
    for j, k, l in product(range(4), range(2), range(4)):
        if (j + 2 * k + l) % 4 == 0 and all((j, k, l)[index] == 0 for index in tests):
            count += 1
    eq(count, expected)

case("SPECTRUM")
# Evaluate transition matrices between opposite eigenstates. Signed xi
# is essential in the mixed term. Pythagorean triples avoid roundoff.
for xi, D, E in [(-3, 4, 5), (3, 4, 5), (0, 5, 5), (5, 12, 13)]:
    H = am(sm(xi, p[2]), sm(D, p[0]))
    P = sm(z(1) / (2 * E), am(sm(E, eye(2)), H))
    N = dm(eye(2), P)
    eq(mm(P, N), sm(0, eye(2)))
    for w in [0, 1, D]:
        A = z(1) / (E * (4 * E * E - w * w))
        target = sm(A, [[4 * D * D - w * w, 2 * i * w * xi], [-2 * i * w * xi, -w * w]])
        for a, b in product(range(2), repeat=2):

            def matrix(j, k, N=N, P=P):
                return trace(mm(N, p[j], P, p[k]))

            eq(
                z(int(a == b)) / E
                - matrix(a, b) / (2 * E - w)
                - matrix(b, a) / (2 * E + w),
                target[a][b],
            )
a, b, w, d = sp.symbols("a b w d", positive=True)
K = sp.Matrix(
    [[(4 * d * d - w * w) * a, 2 * sp.I * w * b], [-2 * sp.I * w * b, -w * w * a]]
)
zero(K.det() + w * w * ((4 * d * d - w * w) * a * a + 4 * b * b))
# The leading threshold integral diverges as 1/sqrt(delta).
h = sp.symbols("h", positive=True)
zero(
    sp.limit(sp.sqrt(h) * sp.integrate(1 / (4 * u * u + h), (u, -1, 1)), h, 0, dir="+")
    - sp.pi / 2
)

case("CHARGE")
# Opposite hidden weights shift both levels in one block equally.
for energy in range(1, 6):
    for shift in range(-energy + 1, energy):
        eq(abs(energy + shift) + abs(-energy + shift), 2 * energy)
    eq(abs(2 * energy + 1) + abs(1), 2 * energy + 2)
xi, mu, r = sp.symbols("xi mu r", real=True)
energy = sp.sqrt((xi - mu) ** 2 + d * d)
zero(sp.diff(energy, mu, 2) - d * d / energy**3)
zero(sp.diff(energy, d, 2) - (xi - mu) ** 2 / energy**3)
zero(sp.diff(energy, d) / d - 1 / energy)
zero(sp.diff(1 / energy, d) + d / energy**3)
zero(sp.diff((xi - mu) / energy, mu) + d * d / energy**3)
zero(sp.diff((r**2 - a**2) ** 2, r).subs(r, a))

case("AXIAL")
# Spin singlet contractions in the nonrelativistic rest frame.
singlet = column([0, 1, -1, 0])
for j, k in product(range(3), repeat=2):
    t = mm(tensor(p[j], p[k]), singlet)
    eq(z(t[1][0] - t[2][0]) / 2, -int(j == k))
for q in [(0, 0, 1), (1, 2, 2), (2, -1, 2)]:
    norm = sum(y * y for y in q)
    eq(sum(z(1) - z(y * y) / norm for y in q), 2)
eq(sum([1, 1, 1]), 3)
# Transfer-angle integral and a subtraction that preserves the total.
m, k, t = sp.symbols("m k t", positive=True)
primitive = -sp.log(m * m + 2 * k * k * (1 - t)) / (4 * k * k)
zero(sp.diff(primitive, t) - 1 / (2 * (m * m + 2 * k * k * (1 - t))))
assert sp.limit(sp.log(1 + 4 * k * k / m**2) / (4 * k * k), m, 0, dir="+") == sp.oo
for j in [-5, 0, 7]:
    eq(3 + z(j) / 10 + z(155906) / 1000000 - z(j) / 10, z(3155906) / 1000000)

case("OFFSET")
# Count the four massless vector species and two Dirac species.
eq(z(4) * 2 - z(2) * 4, 0)
for c in [-3, 0, 3]:
    eq((z(5) + c) - (z(2) + c), 3)
    eq((z(5) + c) + (-z(5) - c), 0)
zero(sp.integrate(k**3 / 4, (k, 0, 1)) - sp.Rational(1, 16))
primitive = (
    k * sp.sqrt(k * k + m * m) * (2 * k * k + m * m) - m**4 * sp.asinh(k / m)
) / 8 - k**4 / 4
zero(sp.diff(primitive, k) - k * k * (sp.sqrt(k * k + m * m) - k))
# The square of an axial spin component in an unpolarized spin state.
eq(trace(p[2]), 0)
eq(trace(mm(p[2], p[2])), 2)
for coef in [1, 2]:
    for j in range(-2, 3):
        aux = -z(j) / (2 * coef)
        eq(2 * coef * aux + j, 0)
        eq(coef * aux * aux + j * aux, -z(j * j) / (4 * coef))
zero((a * r * r + b * r * xi).subs(r, -b * xi / (2 * a)) + b * b * xi**2 / (4 * a))

case("RELIC")
# Radiation-dominated, entropy-conserving evolution after production.
init, rate, x0 = sp.symbols("init rate x0", positive=True)
Y = 1 / (1 / init + rate * (1 / x0 - 1 / u))
zero(sp.diff(Y, u) + rate * Y**2 / u**2)
zero(sp.limit(Y, u, sp.oo) - init * x0 / (x0 + rate * init))
for initial in [1, 2]:
    for rate0 in [0, 1, 3]:
        final = z(initial) / (1 + rate0 * initial)
        eq(z(1) / final - z(1) / initial, rate0)
# Two massless hidden polarizations relative to a two-state fermion unit.
eq(z(2) / (z(7) * 2 / 8), z(8) / 7)
eq(z(8) / (7 * 16), z(1) / 14)

case("METRIC")
# Test the mass, enthalpy and sound-speed transformations.
for j in range(1, 8):
    q = z(j) / 10
    eq(q * (1 + q) + q * q, q * (1 + 2 * q))
    eq((2 * q) / (1 + 2 * q) + z(1) / (1 + 2 * q), 1)
    eq(((1 + 2 * q) * (1 + 2 * q) - 1) / 4, q * (1 + q))
zero(sp.diff(sp.log(1 + 2 * u), u) - sp.diff(u**2, u) / (u + 2 * u**2))
zero(sp.diff(u * u, u) / sp.diff(u + u * u, u) - 2 * u / (1 + 2 * u))
# The trace of the metric equation for f(R)=R+c R^2.
c, curv, box = sp.symbols("c curv box")
f = curv + c * curv**2
zero(
    sp.diff(f, curv) * curv - 2 * f + 3 * sp.diff(f, curv, 2) * box + curv - 6 * c * box
)
for cc in [-1, 0, 1]:
    for R in [-1, 0, 1]:
        eq((1 + 2 * z(cc) * R) * R - 2 * (R + cc * R * R), -R)
# Newtonian normalization-preserving dilation with negative potential energy.
zero(sp.diff(a * u**2 - 2 * a * u, u).subs(u, 1))
zero(sp.diff(a * u**2 - 2 * a * u, u, 2) - 2 * a)

case("FORMS")
# Polynomial closed forms on M31, represented by F=dA.
coords = sp.symbols("x0:4")
vec = [
    coords[(j + 1) % 4] ** 2 * coords[(j + 2) % 4] + coords[(j + 3) % 4]
    for j in range(4)
]


def curl(v, j, k):
    return sp.diff(v[k], coords[j]) - sp.diff(v[j], coords[k])


field = sp.Matrix(4, 4, lambda j, k: curl(vec, j, k))
potential = [
    sp.integrate(
        sum(
            u * coords[j] * field[j, k].subs({x: u * x for x in coords})
            for j in range(4)
        ),
        (u, 0, 1),
    )
    for k in range(4)
]
for j, k in product(range(4), repeat=2):
    zero(curl(potential, j, k) - field[j, k])
# For a homogeneous closed form of degree L, Euler's identity gives
# the two derivative-of-coordinate terms and L radial derivatives.
for degree in range(9):
    eq((z(2) + degree) / (degree + 2), 1)
# A non-flat internal connection obstructs applying d^2=0 to D.
eq(dm(mm(p[0], p[1]), mm(p[1], p[0])), sm(2 * i, p[2]))
case("BRANCH")
# Check both derivatives of the joint potential before using a sign bound.
M, G, P, pair, k = sp.symbols("M G P pair k", positive=True)
eps = sp.sqrt(M**2 + k**2)
xp, xm = eps - mu, -eps - mu
ep, em = sp.sqrt(xp * xp + 4 * pair**2), sp.sqrt(xm * xm + 4 * pair**2)
part = -2 * (ep + em - 2 * k)
zero(sp.diff(part, M) / M + 2 * (xp / ep - xm / em) / eps)
zero(sp.diff(part, pair) / (2 * pair) + 4 * (1 / ep + 1 / em))
zero(sp.diff(pair**2 / G, pair) / (2 * pair) - 1 / G)
zero(sp.diff(M**2 / (4 * P), M) / M - 1 / (2 * P))
# Field-independent offset and inequivalent higher interaction at fixed minimum.
corr = (r * r - a * a) ** 2
for j in [0, 1]:
    zero(sp.diff(corr, r, j).subs(r, a))
zero(sp.diff(corr, r, 2).subs(r, a) - 8 * a**2)
for y in [1, 2, 3]:
    eq((z(y) * y - y * y) * (z(y) * y - y * y), 0)
    eq(12 * z(y) * y - 4 * y * y, 8 * y * y)
# Difference between reported and calculated stiffness at the shown precision.
eq(
    z(539903) / 1000000 - (z(539819) * 10000 + 6454) / 100000 / 100000,
    z(833546) / 100000 / 100000,
)

case("TAIL")
# Algebraic identities used by the analytic shooting comparison.
f1, f2, v1, v2 = sp.symbols("f1 f2 v1 v2")
zero((f1 * v1 - f2 * v2) - (f1 - f2) * v1 - f2 * (v1 - v2))
zero(f1 * f1 - f2 * f2 - (f1 - f2) * (f1 + f2))
zero(f1 * (v2 * f2) - (v1 * f1) * f2 - (v2 - v1) * f1 * f2)
env = (sp.cosh(2 * u) - 1) / 4
zero(sp.diff(env, u, 2) - 4 * env - 1)
zero(env.subs(u, 0))
zero(sp.diff(env, u).subs(u, 0))
zero(sp.integrate(sp.exp(-2 * a * u), (u, 0, sp.oo)) - 1 / (2 * a))
for j in [1, 2, 3, 4]:
    eq(z(j) * (2 * (j + 1)) - (3 * j) * (j + 1), -j * (j + 1))
eq(z(36) / 100000000 / (z(8) / 5), z(225) / 1000000000)
eq(z(34682565) / 10000000 + z(225) / 1000000000, (z(3468256) * 1000 + 725) / 1000000000)
write_program()
verify("build/program.txt")
