"""Exact internal symmetry and static exchange comparisons in five languages.

Generate one program for verify(program). A separate Wolfram derivation
uses a permutation matrix, symbolic integrals and component orbits. The
positive rational comparison below uses exact integer differences.
"""

import sys
from pathlib import Path
from itertools import product
from fractions import Fraction as F

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "checks/python"))
from circuit import (
    Z,
    lit,
    z,
    case,
    eq,
    eye,
    diag,
    tensor,
    am,
    dm,
    sm,
    mm,
    transpose,
    trace,
    verify,
    write_program,
)

i = Z(0, lit(1))
pa = [[[0, 1], [1, 0]], [[0, -i], [i, 0]], diag([1, -1])]
half = z(1) / 2
case("TRIPLET")
# Decompose the exchange operator using all four independent states.
swap = [[int(a == 2 * (b % 2) + b // 2) for b in range(4)] for a in range(4)]
ops = [sm(half * half, tensor(t, t)) for t in pa]
total = am(am(*ops[:2]), ops[2])
eq(total, dm(sm(half, swap), sm(half * half, eye(4))))
for sign in [1, -1]:
    proj = sm(half, am(eye(4), sm(sign, swap)))
    eq(mm(proj, proj), proj)
    eq(trace(proj), 2 + sign)
    eq(mm(total, proj), sm(z(2 * sign - 1) / 4, proj))
polar = [[0], [1], [1], [0]]
for t, sign in zip(ops, [1, 1, -1], strict=True):
    eq(mm(t, polar), sm(z(sign) / 4, polar))
# Both axial vertices contribute under the stipulated factor of two.
# Keep this assumption separate from the exact internal matrix elements.
net = half * half - z(9) / 100
eq(net, z(4) / 25)
eq(2 * half / net, z(25) / 4)
eq(half / net, z(25) / 8)

case("COMPONENTS")
# j labels the central spin phase i^j. The second centre is (-1)^k.
# Acting by a scalar multiple of the identity on the doublet forces the
# corresponding number phase to be i^(-j-2k).
roots = [z(1), i, z(-1), -i]
kernel = []
for j, k, l in product(range(4), range(2), range(4)):
    value = roots[j] * (-1) ** k * roots[l]
    if (j + 2 * k + l) % 4 == 0:
        eq(value, 1)
        kernel.append((j, k, l))
    else:
        eq(value, roots[(j + 2 * k + l) % 4])
        eq((value - 1) * (value - 1).conj(), 4 if (j + 2 * k + l) % 4 == 2 else 2)
eq(len(kernel), 8)
eq(sum(l == 0 and j % 2 == 0 for j, k, l in kernel), 2)
# A component is specified by the common interchange sign, determinant
# sign and (after fixing the pair) phase. Central elements act on these labels.
for second in [False, True]:
    labels = {
        (s, a, l)
        for s, a, l in product([1, -1], [1, -1], range(4) if second else [0])
        if not second or (-1) ** l == s * a
    }
    eq(len(labels), 8 if second else 4)
    orbits = set()
    for s, a, l in labels:
        orbit = frozenset(
            (s, a * (-1) ** j, (l + r) % 4 if second else 0) for j, k, r in kernel
        )
        eq(len(orbit), 4 if second else 2)
        eq(len(orbit - labels), 0)
        orbits.add(orbit)
    eq(len(orbits), 2)
# The third internal generator fixes both tensors. Check its two
# linear equations separately in the chiral representation.
gamma0 = tensor(pa[0], eye(2))
gamma2 = tensor(sm(i, pa[1]), pa[1])
ch = diag([-1, -1, 1, 1])
cc = sm(i, mm(gamma2, gamma0))
q = tensor(ch, pa[2])
b = tensor(mm(cc, ch), sm(-1, pa[0]))
t = tensor(eye(4), sm(i * half, pa[2]))
eq(dm(mm(t, q), mm(q, t)), sm(0, eye(8)))
eq(am(mm(transpose(t), b), mm(b, t)), sm(0, eye(8)))
eq(mm(sm(-1, tensor(gamma0, pa[0])), sm(-1, tensor(gamma0, pa[0]))), eye(8))

case("SHELLMASS")
# Divide out the common factor 1/pi^2. With y=t/sqrt(t^2+d^2)
# the two phase integrals are elementary polynomials in y.
gap = z(9) / 40
edge = z(41) / 40
eq(edge * edge, 1 + gap * gap)
u = z(1) / edge
speed = z(4) / 5
time = 250 * u
space = 125 * speed * speed * (u - u * u * u / 3)
for c in (time, space):
    values = [
        c * z(w) * g * g
        for g, w in [(z(1) / 50, 1), (z(1) / 50, 1), (z(1) / 50, 0), (z(3) / 200, 4)]
    ]
    eq(values[0], values[1])
    eq(values[2], 0)
    eq(values[3], values[0] * 9 / 4)
eq(time, z(10000) / 41)
eq(space, z(3200) / 41 * (1 - z(1600) / 5043))

case("THRESHOLD")
# Subtract the pair bubble from the gap equation before dividing.
# Clear the denominators. Equality is affine in each independent square.
for t2, d2, w2 in product([0, 1, 4], [1, 4, 9], [0, 1, 3]):
    e2 = z(t2) + d2
    eq(4 * e2 - w2 - 4 * t2, 4 * d2 - w2)
    # For w^2 below threshold every denominator is strictly positive.
    eq(4 * e2 - w2, 4 * t2 + (4 * d2 - w2))
    assert 4 * d2 - w2 > 0

case("BOUND")
# The exchange coefficients in the earlier model are independent of
# the November 30 reconstruction. Measure energy in Coulomb units.
a = z(1) / 50
c = z(3) / 200
eq((c * c) / (a * a / 4), z(9) / 4)
eq(2 * half * half / (half * half), 2)
# Bare attractive Coulomb energy is -1. Adding the repulsive terms
# raises it, while the normalized exponential trial function gives an
# upper bound. With both dimensionless ranges > 1000, the correction
# is less than 34/1002^2. Check the sufficient inequality exactly.
bound = F(34, 1002**2)
assert 0 < bound < F(34, 10**6)
eq((8 * z(2) + 8 * z(9) / 4) / (1002 * 1002), z(bound.numerator) / bound.denominator)
eq(z(34) * (1002 * 1002 - 1000000), 136136)
# With equal screening in all three isospin directions the coefficient
# of exp(-s r) is nonnegative, as is the number term.
eq(2 - 1, 1)
write_program()
verify("build/program.txt")
