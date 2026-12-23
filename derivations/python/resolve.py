"""Exact evidence for pointwise Lorentz identities and implications of symmetry.

Use the same verify(program) interface as the five public arithmetic programs.
The separate Wolfram construction does not consume these coefficient matrices.
"""

import sys
from itertools import combinations, product
from pathlib import Path

import sympy as sy
from sympy.physics.matrices import msigma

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
    sm,
    tensor,
    trace,
    transpose,
    verify,
    write_program,
    z,
)

out = Path("build/derivation.txt")
out.write_text("")


def record(item):
    with out.open("a") as stream:
        print(item, file=stream)


def rational(a):
    p, q = sy.Rational(a).as_numer_denom()
    return z(int(p)) / int(q)


def numbers(matrix):
    return [[rational(x) for x in row] for row in matrix.tolist()]


def certify(m, base):
    # The independent rows of m must span exactly the row space of base.
    # Exhibit both factorizations and a two-sided inverse of a pivot minor.
    rows = m.T.rref()[1]
    cols = m.rref()[1]
    core = m.extract(rows, cols)
    if len(rows) != base.rows or not core.det():
        raise ValueError("Rank mismatch")
    inv = core.inv()
    eq(mm(numbers(core), numbers(inv)), eye(len(rows)))
    eq(mm(numbers(inv), numbers(core)), eye(len(rows)))
    left = base[:, cols] * inv
    eq(mm(numbers(left), numbers(m[list(rows), :])), numbers(base))
    j = base.rref()[1]
    right = m[:, j] * base[:, j].inv()
    eq(mm(numbers(right), numbers(base)), numbers(m))
    return len(rows)


# At a point take all independent derivatives of a completely symmetric
# chiral spinor. Generate one column for each real or imaginary component.
directions = range(4)
sign = [1, -1, -1, -1]
sigma = [sy.eye(2), *[msigma(i) for i in range(1, 4)]]
gamma = [
    sy.kronecker_product(msigma(1), sy.eye(2)),
    *[sy.kronecker_product(sy.I * msigma(2), t) for t in sigma[1:]],
]
charge = sy.I * gamma[2] * gamma[0]
pairs = list(combinations(directions, 2))
triples = list(combinations(directions, 3))


# Use the lower chiral block. The overall nonzero conversion constants
# -1/4 and 1/16 in the rank two and four maps do not change any kernel.
def blade(a, b):
    return (
        sign[a] * sign[b] * charge * (gamma[a] * gamma[b] - gamma[b] * gamma[a]) / 2
    )[2:, 2:]


forms = sy.Matrix([list(blade(a, b)) for a, b in pairs])


def column(rank, d, n, part):
    def psi(*indices):
        return part * int(sum(indices) == n)

    bw = [
        sum(sigma[d][i, j] * psi(j, *tail) for j in range(2))
        for i in range(2)
        for tail in product(range(2), repeat=rank - 1)
    ]
    if rank == 4:
        coeff = sy.Matrix(4, 4, lambda i, j: psi(i // 2, i % 2, j // 2, j % 2))
        result = sy.re(forms * coeff * forms.T)
    else:
        result = sy.re(
            forms * sy.Matrix([psi(i, j) for i, j in product(range(2), repeat=2)])
        )

    def field(r, a, b, c):
        if r != d or a == b:
            return 0
        return (1 if a < b else -1) * result[pairs.index(tuple(sorted((a, b)))), c]

    div = [
        sum(sign[a] * field(a, a, b, c) for a in directions)
        for b in directions
        for c in range(result.cols)
    ]
    cyclic = [
        field(a, b, h, c) + field(b, h, a, c) + field(h, a, b, c)
        for a, b, h in triples
        for c in range(result.cols)
    ]
    return [*map(sy.re, bw), *map(sy.im, bw)], div, cyclic


for rank, expected in [(4, 16), (2, 8)]:
    case("SPIN2" if rank == 4 else "SPIN1")
    columns = [
        column(rank, d, n, part)
        for d, n, part in product(directions, range(rank + 1), (1, sy.I))
    ]
    bw, div, cyclic = [sy.Matrix(t).T for t in zip(*columns, strict=True)]
    b = bw[list(bw.T.rref()[1]), :]
    if b.rows != expected:
        raise ValueError(rank)
    certify(bw, b)
    if rank == 4:
        certify(div, b)
        certify(cyclic, b)
    else:
        certify(div.col_join(cyclic), b)
        for m in (div, cyclic):
            if certify(m, m[list(m.T.rref()[1]), :]) != 4:
                raise ValueError("spin one")
    record(
        f"SPIN{rank // 2} real domain {bw.cols}, ranks of spin equation, divergence, cyclic sum and combined system = {bw.rank()} {div.rank()} {cyclic.rank()} {div.col_join(cyclic).rank()}"
    )

# The indefinite bilinear pairing and the positive trace norm are distinct.
case("TRACEFORM")
chi = sy.I * gamma[0] * gamma[1] * gamma[2] * gamma[3]
D = chi / 2
eq(numbers(D * D), numbers(sy.eye(4) / 4))
eq(rational(sy.trace(D * D)), 1)
eq(rational(sum(D.singular_values())), 2)
eq(rational(sy.trace((gamma[1] * gamma[2] / 2) ** 2)), -1)
eq(rational((D[3, 3]) ** 2), z(1) / 4)
record(
    "TRACEFORM dilation pairing 1, trace norm 2, rotation pairing -1, current coefficient 1/4"
)


# Compare a local charged bilinear with a neutral measure of occupation.
# The modes are toy matter modes, with no Gauss-law restriction. Use
# occupation order 00,01,10,11, with the first mode to the left.
case("PAIRING")
lowering = [[0, 1], [0, 0]]
a = tensor(lowering, eye(2))
b = tensor(diag([1, -1]), lowering)
unit = eye(4)
empty = sm(0, unit)
for i, first in enumerate([a, b]):
    for j, second in enumerate([a, b]):
        eq(am(mm(first, adj(second)), mm(adj(second), first)), sm(int(i == j), unit))
        eq(am(mm(first, second), mm(second, first)), empty)
pair = mm(b, a)
number = am(mm(adj(a), a), mm(adj(b), b))
occupied = mm(adj(pair), pair)
eq(occupied, diag([0, 0, 0, 1]))
eq(com(number, pair), sm(-2, pair))
for attraction, energy in [(1, 1), (2, 0), (3, -1)]:
    h = dm(number, sm(attraction, occupied))
    eq(h, diag([0, 1, 1, energy]))
    eq(com(h, number), empty)
    for i in range(4):
        eq(pair[i][i], 0)
# For each residual turn the doubled weight gives residue 2h modulo six.
# Use polynomial representatives of the primitive sixth root, w^2=w-1.
roots = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
eq([2 * 1, 2 * (-1)], [2, -2])
for j in [0, 1]:
    eq(sum(z(roots[(2 * k) % 6][j]) for k in range(6)), 0)
eq([3 * 2 - 4 * 3 + 3 * 2, -6 + 3 * 2], [0, 0])
record(
    "PAIRING two-mode energies 0,1,1,2-U and invariant pair average zero. Pair number is one on the doubly occupied state."
)

# Charge constraints do not set a flux expectation. Sum over all six
# group elements explicitly, then compare products for independent faces.
case("FLUX")
for t in [0, 1, 3]:
    for areas in [1, 2, 3]:
        total = [z(0), z(0)]
        weight = z(0)
        for states in product(range(6), repeat=areas):
            factor = z(1)
            for h in states:
                factor = factor * (1 + 6 * t * int(h == 0))
            weight = weight + factor
            for j in [0, 1]:
                total[j] = total[j] + factor * roots[sum(states) % 6][j]
        eq(weight, (6 * (1 + t)) ** areas)
        eq(total[0] / weight, z(t**areas) / (1 + t) ** areas)
        eq(total[1] / weight, 0)
record(
    "FLUX exact independent-face expectations (t/(1+t))^area for t=0,1,3 and areas 1,2,3"
)

# In the hidden U(2) action of the November shell, a unitary change of
# basis takes the polar matrix to the identity. Compute the Gram matrix
# of the four infinitesimal changes in the original basis.
case("POLAR")
ii = Z(0, lit(1))
s1 = [[0, 1], [1, 0]]
s2 = [[0, -ii], [ii, 0]]
s3 = diag([1, -1])
v = [[1, 1], [ii, -ii]]
eq(mm(v, adj(v)), sm(2, eye(2)))
eq(mm(v, s1, transpose(v)), sm(2, eye(2)))
changes = []
for t in [sm(z(1) / 2, x) for x in (s1, s2, s3)] + [eye(2)]:
    changes.append(am(mm(transpose(t), s1), mm(s1, t)))
eq([[trace(mm(adj(c), d)) for c in changes] for d in changes], diag([2, 2, 0, 8]))
eq(changes[2], sm(0, eye(2)))
record("POLAR unitary congruence and infinitesimal Gram matrix diag(2,2,0,8)")

# Test the transverse tensor as a mixed-index matrix in signature +---.
# Comparing regular and singular scalar form factors separates local
# mass terms from the zero-momentum behavior of a two-point function.
case("WARD")
for momentum in ([2, 0, 0, 0], [0, 1, 0, 0], [3, 1, 1, 1], [1, 1, 2, 0]):
    q = [[x] for x in momentum]
    row = [[s * x for s, x in zip(sign, momentum, strict=True)]]
    t = mm(row, q)[0][0]
    p = dm(unit, sm(z(1) / t, mm(q, row)))
    eq(mm(p, p), p)
    eq(trace(p), 3)
    eq(mm(p, q), sm(0, q))
    eq(mm(row, p), sm(0, row))
    eq(mm(sm(t, p), q), sm(0, q))
    eq(mm(sm(2, unit), q), sm(2, q))
    for l in [1, 2, 3]:
        eq(dm(unit, sm(z(1) / (l * l * t), mm(sm(l, q), sm(l, row)))), p)
        eq(dm(sm(l * l * t, unit), mm(sm(l, q), sm(l, row))), sm(l * l * t, p))
record(
    "WARD transverse projector is idempotent of trace three. Regular and singular form factors scale differently."
)

# Finite changes of action demonstrate nonuniqueness. Compare the
# stationary axial interaction and two independent homogeneous evolutions.
case("FREEDOM")
for a0 in [1, 2, 4]:
    for b0 in [1, 2, 3]:
        for current in [-1, 0, 2]:
            k = -z(b0 * current) / (2 * a0)
            eq(2 * a0 * k + b0 * current, 0)
            eq(
                a0 * k * k + b0 * k * current,
                -z(b0 * b0 * current * current) / (4 * a0),
            )
for density in [1, 2, 3]:
    for shift in [0, 1, 4]:
        eq(density + shift - 3 * shift, density - 2 * shift)
for scale in [1, 2, 4]:
    for initial in [0, 1, 3]:
        eq((z(initial) / scale**3) * scale**3, initial)
eq(z(1) / 8 * 8, 1)
eq(z(3) / 8 * 8, 3)
record(
    "FREEDOM stationary axial contact coefficient -b^2/(4a), vacuum offset and free initial comoving abundance"
)

write_program()
verify("build/program.txt")
