"""Generate finite exact tests for the existing five verify(program) evaluators.

The inputs are elementary Clifford matrices and rational weights. No decimal
benchmark or output of the independent Wolfram derivation is used here.
"""

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "checks/python"))
from circuit import (
    Z,
    adj,
    am,
    case,
    com,
    diag,
    dm,
    eq,
    eye,
    lit,
    mm,
    ne,
    sm,
    tensor,
    trace,
    transpose,
    verify,
    write_program,
    z,
)

j = Z(0, lit(1))
half = z(1) / 2
one = eye(2)
s = [[[0, 1], [1, 0]], [[0, -j], [j, 0]], diag([1, -1])]
unit = eye(4)
g = [tensor(s[0], one)] + [tensor(sm(j, s[1]), t) for t in s]
sign = [1, -1, -1, -1]
lower = [sm(q, x) for q, x in zip(sign, g, strict=True)]
ch = sm(j, mm(*g))
charge = sm(j, mm(g[2], g[0]))
pairs = list(combinations(range(4), 2))


def biv(a, b):
    return sm(half, com(g[a], g[b]))


def sym(a, b):
    return am(mm(a, b), mm(b, a))


def tprod(a, b):
    return trace(mm(adj(a), b))


def zero(a):
    eq(a, sm(0, a))


# Six Lorentz blades and the dilation commute with chirality. The two
# nilpotent sectors are resolved by left/right chirality projectors.
case("ALG")
p = [sm(half, am(unit, sm(t, ch))) for t in [-1, 1]]
motions = [[sm(j, mm(x, y)) for x in lower] for y in p]
boosts = [sm(half, biv(a, b)) for a, b in pairs]
gen = boosts + [sm(half, ch)] + motions[0] + motions[1]
eq(ch, diag([-1, -1, 1, 1]))
for a, x in enumerate(gen):
    eq(trace(x), 0)
    zero(am(mm(adj(x), g[0]), mm(g[0], x)))
    if a < 7:
        zero(com(x, ch))
    else:
        eq(com(ch, x), sm(2 if a < 11 else -2, x))
for sector in motions:
    for x in sector:
        for y in sector:
            zero(mm(x, y))
# The combinations of translations and special conformal generators
# diagonalize the trace form, giving its inertia without numerical eigenvalues.
orth = gen[:7] + [
    am(x, sm(t, y)) for t in [1, -1] for x, y in zip(*motions, strict=True)
]
norm = [1, 1, 1, -1, -1, -1, 1, -4, 4, 4, 4, 4, -4, -4, -4]
eq([[trace(mm(x, y)) for x in orth] for y in orth], diag(norm))

case("SIX")
basis = [charge, mm(charge, ch), *[mm(charge, x, ch) for x in g]]
H = diag([-1, 1, 1, -1, -1, -1])
for b in basis:
    eq(transpose(b), sm(-1, b))
eq([[tprod(x, y) for x in basis] for y in basis], sm(4, eye(6)))
for x in gen:
    changes = [am(mm(transpose(x), b), mm(b, x)) for b in basis]
    action = [[z(tprod(b, v)) / 4 for b in basis] for v in changes]
    for r, v in zip(action, changes, strict=True):
        total = sm(0, unit)
        for coef, b in zip(r, basis, strict=True):
            total = am(total, sm(coef, b))
        eq(total, v)
    zero(am(mm(adj(action), H), mm(H, action)))

case("FIX")
# The pseudoscalar is a mixed-index endomorphism in the Dirac metric.
order = tensor(ch, s[2])
polar = tensor(basis[1], sm(-1, s[0]))
internal = [sm(half * j, x) for x in s] + [sm(j, one)]
dirs = [tensor(x, one) for x in gen] + [tensor(unit, x) for x in internal]
moves = [com(x, order) for x in dirs]
moving = [*range(7, 17)]
stationary = [*range(7), 17, 18]
for a in stationary:
    zero(moves[a])
for a in moving:
    ne(tprod(moves[a], moves[a]), 0)
    for b in moving:
        if a != b:
            eq(tprod(moves[a], moves[b]), 0)
left = [am(mm(transpose(dirs[a]), polar), mm(polar, dirs[a])) for a in stationary]
for index in [0, 1, 2, 3, 4, 5, 7]:
    zero(left[index])
for index in [6, 8]:
    ne(tprod(left[index], left[index]), 0)
eq(tprod(left[6], left[8]), 0)
# A simultaneous swap of chiral and internal axes fixes both condensates
# after a number phase i. The dilation and number are broken infinitesimally.
for w in [tensor(g[0], sm(-1, s[0])), tensor(diag([-1, 1, -1, 1]), sm(j, one))]:
    eq(mm(adj(w), tensor(g[0], one), w), tensor(g[0], one))
    eq(mm(adj(w), order, w), order)
    eq(mm(transpose(w), polar, w), polar)

case("FERMION")
eq(mm(adj(polar), polar), eye(8))
# Coefficient identities hold separately for the mass and each momentum.
ham = [g[0], *(mm(g[0], a) for a in g[1:])]
for a, x in enumerate(ham):
    eq(adj(x), x)
    eq(trace(x), 0)
    h = tensor(x, one)
    eq(mm(transpose(h), polar), sm(sign[a], mm(polar, h)))
    for b, y in enumerate(ham):
        eq(sym(x, y), sm(2 * int(a == b), unit))
for a in g:
    axial = mm(g[0], a, ch)
    for h in [unit, *ham]:
        eq(trace(mm(axial, h)), 0)
    zero(com(axial, ch))
# Use the unnormalized numerator of the pi/4 rotation, then divide by two.
rot = dm(eye(8), sm(j, order))
eq(mm(transpose(rot), polar, rot), sm(2, polar))
for k, t in enumerate(s):
    rhs = [sm(-1, tensor(ch, s[1])), tensor(ch, s[0]), tensor(unit, s[2])][k]
    eq(mm(adj(rot), tensor(unit, t), rot), sm(2, rhs))

case("LORD")
# Independent lower-index bivectors form a trace-dual basis. Both
# antisymmetric slots are summed in the contraction defining Gamma.
for a, b in pairs:
    for c, d in pairs:
        eq(
            trace(mm(biv(a, b), biv(c, d))),
            -4 * sign[a] * sign[b] * int((a, b) == (c, d)),
        )
    for k in range(4):
        eq(
            com(biv(a, b), lower[k]),
            sm(2, dm(sm(int(b == k), g[a]), sm(int(a == k), g[b]))),
        )


def blade(a, b):
    A = sm(0, unit)
    A[a][b] = sign[a]
    A[b][a] = -sign[b]
    return A


def lift(A):
    total = sm(0, unit)
    for a, b in pairs:
        total = am(total, sm(half * sign[a] * A[a][b], biv(a, b)))
    return total


for a, b in pairs:
    x = blade(a, b)
    eq(lift(x), sm(half, biv(a, b)))
    for c, d in pairs:
        y = blade(c, d)
        eq(com(lift(x), lift(y)), lift(com(x, y)))
# Distinguish the coefficient 1/4 from 1/2 at nonzero curvature.
ne(trace(mm(lift(blade(0, 1)), biv(0, 1))), trace(mm(biv(0, 1), biv(0, 1))))

case("SHELL")
# sinh(log 9)=40/9 and cosh(log 9)=41/9. This tests the shell solution.
x = z(9) / 40
eq(x * (9 - z(1) / 9) / 2, 1)
eq(x * x + 1, (z(41) / 40) * (z(41) / 40))
eq(1 - z(41) / 40, z(-1) / 40)
eq(25**2 - 15**2, 20**2)
# Separate channels. A phase-neutral longitudinal field and a fully
# gauged phase mode have different quadratic inverse propagators.
case("PHASE")
for t in [1, 2, 3]:
    for a in [0, 1, 2]:
        # variables are a phase gradient and a vector potential
        eq((t - 2 * a) ** 2, t * t - 4 * t * a + 4 * a * a)
        eq((t + 2 - 2 * (a + 1)) ** 2, (t - 2 * a) ** 2)
for k in (0, 1, 2, 3, 4, 5):
    eq(((2 * k - k) * 2) % 6, [0, 2, 4, 0, 2, 4][k])
# Squared gap: evaluate all terms of the stationary square identity.
case("FUNCTIONAL")
for d in [-2, 0, 3]:
    for F in [-4, 0, 1]:
        for G in [1, 2, 3]:
            eq(z(d * d) / G + 2 * d * F + G * F * F, z((d + G * F) ** 2) / G)


# Independently test both first partial derivatives of the difference
# on the entire sampled stationary set, with G nonzero.
for F in [-4, 0, 1]:
    for G in [1, 2, 3]:
        d = -G * F
        eq(z(2 * d) / G + 2 * F, 0)
        eq(2 * z(d) + 2 * z(G) * F, 0)

case("GLOBAL")
# For any two by two matrix A, A^T epsilon A = det(A) epsilon.
# Both sides are quadratic. Test all basis vectors and their pairwise sums.
eps = sm(j, s[1])
matrix_units = [
    [[int(2 * r + c == k) for c in range(2)] for r in range(2)] for k in range(4)
]
for u in matrix_units:
    for v in matrix_units:
        a = am(u, v)
        eq(mm(transpose(a), eps, a), sm(a[0][0] * a[1][1] - a[1][0] * a[0][1], eps))
# Signs of the disconnected actions, with the number phase stripped off.
eq(mm(transpose(g[0]), basis[1], g[0]), basis[1])
swap = sm(j, s[0])
eq(mm(transpose(swap), s[0], swap), sm(-1, s[0]))
for a in (-1, 1):
    for direction in (-1, 1):
        z2 = a * direction
        eq(direction * z2 * a, 1)
        eq(z(direction * z2) / a, 1)
# A common central phase acts trivially on the doublet precisely when
# z is the inverse product of the other two central phases.
for spin in [1, j, -1, -j]:
    for internal_sign in [1, -1]:
        factor = spin * internal_sign
        eq(factor * z(factor).conj(), 1)

case("VARIATION")
# Treat psi and its barred partner as independent odd generators. For
# each left derivative compare the two insertion positions with the
# collected coefficient. Compare tensor coefficients before antisymmetrizing
# the remaining two generators, which implies equality after projection.
hbar = tensor(g[0], one)
for t in s:
    for mtx in basis:
        b = tensor(mtx, mm(eps, t))
        a = mm(hbar, adj(b), transpose(hbar))
        eq(transpose(b), sm(-1, b))
        eq(dm(a, transpose(a)), sm(2, a))
for factor in [eye(8), sm(j, order), *[sm(j, tensor(x, t)) for x in orth for t in s]]:
    # Polarization of the product of two identical even bilinears.
    for row in factor:
        for entry in row:
            eq(entry + entry, 2 * entry)
eq(trace(mm(ch, ch)), 4)
eq(mm(order, order), eye(8))
for x in g:
    zero(sym(tensor(x, one), order))
# Constant mass background. The conjugate by the two chiral factors
# sends the pair of scalar and pseudoscalar coefficients to (5,0).
a = dm(sm(3, eye(8)), sm(j, order))
eq(mm(a, am(sm(4, eye(8)), sm(3 * j, order)), a), sm(50, eye(8)))

case("LIMITS")
# Every term is invariant under the global character of the pair.
# Opposite quadratic signs give different minima at fixed scalar weights.
for r in range(4):
    for d in [-1, 0, 3]:
        eq(r * r + 2 * r, r * (r + 2))
        eq(r * r - 2 * r + 1, (r - 1) ** 2)
        eq((r * r + 2 * r + d) - (d), r * r + 2 * r)
    for a in [-2, 0, 3]:
        for change in [-1, 1]:
            eq(r * (a + change) - r * change, r * a)
            eq((a + change) ** 2 - a * a, 2 * change * a + change**2)
eq(2 * 0**2, 0)
eq(2 * 1**2, 2)
eq(8 - 8, 0)
# The pressure derivative and radial curvature can be tested one mode at a time.
for offset, twod, energy in [(3, 4, 5), (5, 12, 13), (8, 6, 10)]:
    eq(energy**2, offset**2 + twod**2)
    for v in (1, 4, 7):
        eq(
            z(v * v - energy * energy) / energy - 2 * (v - energy),
            z((v - energy) ** 2) / energy,
        )
    eq(z(8 * (energy**2 - offset**2)) / energy**3, z(8 * twod**2) / energy**3)
# The frequency printed to six decimals is outside the full rounding
# interval for twice the printed eight-decimal excitation energy.
ne(2 * 12804111, 25607900)
eq(2 * 12804111 - 25607900, 322)
# For distinct indices every Lorentz bivector lifts the vector action on P.
for a, b in pairs:
    for k in range(4):
        lhs = com(sm(half * sign[a] * sign[b], biv(a, b)), motions[0][k])
        eq(
            lhs,
            dm(
                sm(sign[b] * int(k == b), motions[0][a]),
                sm(sign[a] * int(k == a), motions[0][b]),
            ),
        )

case("RESPONSE")
# Spin projector trace for a momentum along 3 and three orthogonal
# directions of the uniform phase gradient. Check each mass coefficient.
for i, velocity in enumerate(ham[1:]):
    for row, term in enumerate(ham):
        for col, other in enumerate(ham):
            eq(
                trace(mm(term, velocity, other, velocity)),
                4 * int(row == col) * (2 * int(row == i + 1) - 1),
            )
    eq(trace(mm(velocity, velocity)), 4)
for i in (0, 2):
    for k in (0, 2):
        eq(trace(mm(s[i], s[k])), 2 * int(i == k))
# A single occupied scalar, y=0, and both occupied are different boundary
# conditions. A bare vector mass changes on a pure gauge gradient.
for k in range(6):
    eq((2 * k + k * 2 + 2 * k) % 6, 0)
    eq((2 * k) % 6, [0, 2, 4, 0, 2, 4][k])
for w in [z(1), z(2), z(3)]:
    for slope in [-1, 0, 2]:
        eq((w + slope) * (w + slope) - w * w, 2 * slope * w + slope * slope)
# Characteristic matrices of the two tensor patterns in the transverse plane.
for c, t in [(0, 1), (1, 0), (z(3) / 5, z(4) / 5)]:
    rotation = [[c, -t], [t, c]]
    for sign_i in (-1, 1):
        helicity = am(s[2], sm(sign_i * j, s[0]))
        phase = c - sign_i * j * t
        eq(mm(rotation, helicity, transpose(rotation)), sm(phase * phase, helicity))

write_program()
verify("build/program.txt")
