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
from circuit import case, eq, eye, mm, verify, write_program, z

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

write_program()
verify("build/program.txt")
