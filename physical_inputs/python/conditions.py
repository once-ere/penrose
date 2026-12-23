"""Exact checks for conditional physical conclusions.

Run bash physical_inputs/conditions.sh in the Penrose project directory.
The common program is evaluated by all five interpreters. SymPy checks
general identities in addition to the small rational examples.
"""

import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "checks/python"))
from circuit import (
    adj,
    am,
    case,
    diag,
    eq,
    eye,
    mm,
    sm,
    tensor,
    trace,
    verify,
    write_program,
    z,
)


def zero(value):
    if sp.simplify(value) != 0:
        raise ArithmeticError(value)


case("PAIRFIELD")
# The complex pair field is an independent bosonic variable. Its cubic
# interaction uses hidden scalar weights (3,0) and (2,2) to conserve charge.
for a, b, c in [(2, 3, 2), (-2, 0, 2)]:
    eq(3 * z(a) - 4 * b + 3 * c, 0)
for h in range(6):
    eq((z(2) * h - 6 * (2 * h // 6)), [0, 2, 4, 0, 2, 4][h])
x, lam, kappa, alpha = sp.symbols("x lam kappa alpha", positive=True)
potential = alpha * x**2 - 2 * kappa * x**3 + lam * x**4
zero(potential - x**2 * (lam * (x - kappa / lam) ** 2 + alpha - kappa**2 / lam))
zero(sp.diff(potential, x) - 2 * x * (alpha - 3 * kappa * x + 2 * lam * x * x))
high = (3 * kappa + sp.sqrt(9 * kappa**2 - 8 * lam * alpha)) / (4 * lam)
zero(sp.diff(potential, x).subs(x, high))
zero(
    sp.diff(potential, x, 2).subs(x, high)
    - 2 * high * sp.sqrt(9 * kappa**2 - 8 * lam * alpha)
)
# At unit coefficients the coexistence value is 1. The radial minimum
# for alpha=0 occurs at 3/2, as the independent stationary equation shows.
for a in [0, 1, 2]:
    for j in range(13):
        q = z(j) / 4
        eq(q * q * (a - 2 * q + q * q), q * q * ((q - 1) * (q - 1) + a - 1))
q = z(3) / 2
eq(4 * q * q * q - 6 * q * q, 0)
eq(q * q * q * (q - 2), -z(27) / 16)

case("LONGITUDINAL")
# Define the two terms of the static spatial kernel explicitly. The
# unphysical denominator cancels even with a longitudinal current.
s, b, gauge = sp.symbols("s b gauge", positive=True)
vec = 1 / (s + b) - (1 - gauge) * s / ((s + b) * (s + gauge * b))
phase = s / (b * (s + gauge * b))
zero(vec + phase - 1 / b)
zero(sp.diff(vec + phase, gauge))
zero(3 / (s + b) + s / (b * (s + b)) - 2 / (s + b) - 1 / b)
for w in (1, 2, 4):
    for g in (1, 2, 3):
        for transfer in [0, 1, 3, 8]:
            t = z(transfer)
            c = z(g - 1) / ((t + w) * (t + g * w)) + z(1) / (w * (t + g * w))
            eq(c, z(1) / (w * (t + w)))
            eq(z(3) / (t + w) + c * t - z(1) / w, z(2) / (t + w))
# Normalized three-dimensional Green function away from the origin
# and the flux of its gradient at the origin.
mass = sp.symbols("mass", positive=True)
Y = sp.exp(-mass * x) / (4 * sp.pi * x)
zero(sp.diff(Y, x, 2) + 2 * sp.diff(Y, x) / x - mass**2 * Y)
zero(sp.limit(-4 * sp.pi * x**2 * sp.diff(Y, x), x, 0, dir="+") - 1)

case("OCCUPATION")
# Restrict both fermions to unoccupied levels in [l,W] above the Fermi
# surface. A constant form factor gives an exact rank-one problem.
l, width, strength = sp.symbols("l width strength", positive=True)
binding = sp.Symbol("binding", real=True)
# Let y measure the distance from the lower edge and let h=2l+B.
# The integrand stays regular for h>0, including negative B.
dist, edge = sp.symbols("dist edge", positive=True)
zero(sp.diff(sp.log(edge + 2 * dist) / 2, dist) - 1 / (edge + 2 * dist))
primitive = sp.log(2 * x + binding) / 2
zero(sp.diff(primitive, x) - 1 / (2 * x + binding))
ratio = sp.exp(2 / strength)
root = 2 * (width - ratio * l) / (ratio - 1)
zero((2 * width + root) / (2 * l + root) - ratio)
zero(2 * l + root - 2 * (width - l) / (ratio - 1))
# Monotonicity for the full domain, with span W-l>0.
span = sp.symbols("span", positive=True)
slope = sp.diff(sp.log((edge + 2 * span) / edge) / 2, edge)
zero(slope + span / (edge * (edge + 2 * span)))
if sp.simplify(slope).is_negative is not True:
    raise ArithmeticError("Sign of the derivative of the integral")
zero(sp.diff(root, l) + 2 * ratio / (ratio - 1))
zero(sp.limit(root.subs(l, 0), strength, 0, dir="+"))
for factor in (2, 3, 5):
    for j in range(4):
        lower = z(j) / 10
        energy = 2 * (1 - factor * lower) / (factor - 1)
        eq(2 + energy, factor * (2 * lower + energy))
eq(2 * (1 - z(3) / 4) / (3 - 1), z(1) / 4)
eq(2 * (1 - z(3) / 3) / (3 - 1), 0)

case("SPINSTATE")
# Explicit two-mode Fock space, ordered by occupation of modes 1 and 2.
destroy = [[0, 1], [0, 0]]
a = tensor(destroy, eye(2))
bop = tensor(diag([1, -1]), destroy)
for j, f in enumerate((a, bop)):
    for k, g in enumerate((a, bop)):
        eq(am(mm(f, adj(g)), mm(adj(g), f)), sm(int(j == k), eye(4)))
        eq(am(mm(f, g), mm(g, f)), sm(0, eye(4)))
n1, n2 = (mm(adj(f), f) for f in [a, bop])
number = am(n1, n2)
spin = am(n1, sm(-1, n2))
sq = mm(spin, spin)
normal = am(sq, sm(-1, number))
eq(normal, sm(-2, mm(n1, n2)))
for weights, second, ordered in [([0, 1, 1, 0], 1, 0), ([1, 0, 0, 1], 0, -1)]:
    rho = sm(z(1) / 2, diag(weights))
    for op, answer in [(number, 1), (spin, 0), (sq, second), (normal, ordered)]:
        eq(trace(mm(rho, op)), answer)

case("HARTREE")
# Rescale the equation to i u_t = -Delta u - (1/r * |u|^2)u.
# With t'=hbar*t/(2m), the squared amplitude scale is 2Gm^3/hbar^2.
hbar, G, m, a1, a2 = sp.symbols("hbar G m a1 a2", positive=True)
tau = hbar / (2 * m)
amp2 = 2 * G * m**3 / hbar**2
zero(hbar**2 / (2 * m) / (hbar * tau) - 1)
zero(G * m**2 / (amp2 * hbar * tau) - 1)
zero(sp.integrate(x**2 / x**2, (x, 0, 1)) - 1)
zero(sp.integrate(x**2 / x**4, (x, 1, sp.oo)) - 1)
zero((a1 + a2) ** 3 - a1**3 - a2**3 - 3 * a1 * a2 * (a1 + a2))
# A test function with unit squared norm, kinetic energy K>0 and
# interaction energy -J<0 has negative energy at scale J/(2K).
kinetic, attraction = sp.symbols("kinetic attraction", positive=True)
dilation = attraction / (2 * kinetic)
trial = sp.simplify(kinetic * dilation**2 - attraction * dilation)
zero(trial + attraction**2 / (4 * kinetic))
if trial.is_negative is not True:
    raise ArithmeticError("Energy at fixed squared norm")
for j in (1, 2, 3):
    f = z(j)
    eq((f * f) * (f * f) / (f * f * f), f)
    eq((f * f * f) * (f * f * f) / (f * f * f), f * f * f)
    eq((f * f * f * f) * (f * f * f * f) * f / (f * f * f * f * f * f), f * f * f)
    for k in (1, 2, 3):
        eq((f + k) * (f + k) * (f + k) - f * f * f - k**3, 3 * f * k * (f + k))

case("DILUTION")
# The background a(t)=(t/t0)^(2/3) is prescribed. Test both the
# scalar equation and the work term without any numerical evolution.
time, omega, offset, t0, amplitude = sp.symbols(
    "time omega offset t0 amplitude", positive=True
)
field = amplitude * sp.sin(omega * time + offset) / time
scale = (time / t0) ** sp.Rational(2, 3)
velocity = sp.diff(field, time)
zero(
    sp.diff(velocity, time)
    + 3 * sp.diff(scale, time) / scale * velocity
    + omega**2 * field
)
rho = (velocity**2 + omega**2 * field**2) / 2
pressure = rho - omega**2 * field**2
zero(sp.diff(scale**3 * rho, time) + pressure * sp.diff(scale**3, time))
theta = omega * time + offset
correction = (
    1 - sp.sin(2 * theta) / (omega * time) + (sp.sin(theta) / (omega * time)) ** 2
)
zero(
    sp.trigsimp(
        2 * t0**2 * scale**3 * rho / (amplitude**2 * omega**2) - correction, method="fu"
    )
)
for p, q, r in [(0, 1, 1), (1, 0, 1), (3, 4, 5), (4, -3, 5)]:
    for n in [1, 2, 10]:
        v = z(q) / r - z(p) / (r * n)
        eq(
            v * v + z(p * p) / (r * r),
            1 - z(2 * p * q) / (r * r * n) + z(p * p) / (r * r * n * n),
        )

case("REGULARITY")
# Check the change of variable on polynomials, radial inverse and mass
# normalization directly. These checks complement the rational certificate.
t, u, v, radius = sp.symbols("t u v radius", positive=True)
for j in range(1, 9):
    r = 6 * sp.sqrt(t) / (1 - t)
    p = t**j
    radial = sp.diff(r**2 * sp.diff(p, t) / sp.diff(r, t), t) / (r**2 * sp.diff(r, t))
    zero(
        36 * (1 + t) ** 3 * radial
        - 2
        * (1 - t) ** 4
        * (2 * t * (1 + t) * sp.diff(p, t, 2) + (3 + t) * sp.diff(p, t))
    )
    zero(sp.limit(sp.diff(p, t) / sp.diff(r, t), t, 0, dir="+"))
    eq((z(j) + 2) * (j + 3) * z(1) / ((j + 2) * (j + 3)), 1)
    eq(2 * z(j) * (2 * j + 1), 4 * z(j) * (j - 1) + 6 * j)
zero(
    4 * sp.pi * m * radius**3 * hbar**2 / (8 * sp.pi * G * m**3 * radius**4)
    - hbar**2 / (2 * G * m**2 * radius)
)
zero(
    sp.integrate(v * (1 - v / x) * v**u, (v, 0, x)) - x ** (u + 2) / ((u + 2) * (u + 3))
)
write_program()
verify("build/program.txt")
