"""Compile exact comparison tests for the five rational evaluators in checks/.
The shared instructions test the same finite cases in every language. They do
not implement a solver. Wolfram and Python also check the boost independently.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "checks/python"))
import circuit as c

# Basis for the four by four chiral matrices, with time first.
c.case("FRAME")
one = c.z(1)
imaginary = c.Z(0, c.lit(1))
unit = c.eye(2)
pauli = [unit, [[0, 1], [1, 0]], [[0, -imaginary], [imaginary, 0]], c.diag([1, -1])]
metric = c.diag([1, -1, -1, -1])
order = c.mat(4, 4, lambda a, b: int((a + 1) % 4 == b))
c.eq(c.sm(-1, c.mm(c.transpose(order), c.diag([1, 1, 1, -1]), order)), metric)
# Example event (5,1,2,3) with a nontrivial determinant.
c.eq(c.det(c.combine([5, 1, 2, 3], pauli)), 11)

c.case("WEYL")
gammas = [c.tensor(pauli[1], unit)] + [
    c.tensor(c.sm(imaginary, pauli[2]), s) for s in pauli[1:]
]
chirality = c.sm(imaginary, c.mm(*gammas))
c.eq(chirality, c.diag([-1, -1, 1, 1]))
# Positive diagonal boost. Compare the upper-right entries in the Clifford action.
right = c.diag([2, one / 2])
spin = c.diag([one / 2, 2, 2, one / 2])
reverse = c.diag([2, one / 2, one / 2, 2])
for j, gamma in enumerate(gammas):
    x = c.mm(right, pauli[j], right)
    coefficients = [c.z(c.trace(c.mm(p, x))) / 2 for p in pauli]
    c.eq(c.mm(reverse, gamma, spin), c.combine(coefficients, gammas))
c.eq(c.mm(reverse, gammas[0], spin)[0][2], 4)
c.eq(c.mm(spin, gammas[0], reverse)[0][2], one / 4)
c.ne(c.mm(spin, gammas[0], reverse)[0][2], 4)

c.case("CIRCLE")


# Construct the upper block of Gamma^5 Gamma^6 from the two t matrices.
def alternating(a, b, d):
    return int((a, b, d) in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]) - int(
        (a, d, b) in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]
    )


def twice_t(h):
    def entry(i, j):
        a, b = i + 1, j + 1
        return -alternating(h, a, b) + int(a == h and b == 4) - int(a == 4 and b == h)

    return c.mat(4, 4, entry)


circle = c.mm(twice_t(2), twice_t(1))
c.eq(c.mm(circle, circle), c.sm(-1, c.eye(4)))
c.eq(c.mm(chirality, chirality), c.eye(4))

c.case("PAIR")
# Transpose is linear, including on imaginary entries. Compare the exchange signs.
charge = c.sm(imaginary, c.mm(gammas[2], gammas[0]))
pair = c.mm(charge, chirality)
epsilon = c.sm(imaginary, pauli[2])
c.eq(pair, c.sm(-1, c.tensor(unit, epsilon)))
c.eq(c.transpose(pair), c.sm(-1, pair))
for generator in pauli:
    kernel = c.tensor(pair, c.mm(epsilon, generator))
    c.eq(c.transpose(kernel), c.sm(1 if generator == unit else -1, kernel))
# The third component has one negative off-diagonal entry in each row.
c.eq(c.mm(epsilon, pauli[3]), c.sm(-1, pauli[1]))
# Exchange weights on |up,down> + |down,up>, normalized by its squared norm.
state = [0, 1, 1, 0]
for matrix, answer in zip(pauli, [1, one / 4, one / 4, -one / 4], strict=True):
    t = matrix if matrix == unit else c.sm(one / 2, matrix)
    c.eq(c.z(c.dot(state, c.apply(c.tensor(t, t), state))) / 2, answer)

c.case("CENTER")
# On the doublet, (-identity,-1) and (identity,1) have the same action.
for sign in (-1, 1):
    c.eq(c.sm(sign, c.sm(sign, unit)), unit)
c.eq(c.det([[3, 0], [2, 2]]), 6)

c.case("CONNECTION")
# At one event choose a nonscalar change, its derivative and a connection.
change = [[1, 2], [0, 1]]
inverse = [[1, -2], [0, 1]]
derivative = [[2, 1], [3, -1]]
connection = [[1, 2], [4, -1]]
for sign in (-1, 1):
    homogeneous = c.mm(change, connection, inverse)
    inhomogeneous = c.mm(derivative, inverse)
    for branch in (1, -1):
        transformed = c.dm(homogeneous, c.sm(branch * sign, inhomogeneous))
        residual = c.am(
            derivative,
            c.sm(sign, c.dm(c.mm(transformed, change), c.mm(change, connection))),
        )
        c.eq(residual, c.sm(1 - branch, derivative))

c.case("TRACE")
for a, ga in enumerate(gammas):
    for b, gb in enumerate(gammas):
        c.eq(c.trace(c.mm(c.sm(metric[a][a], ga), gb)), 4 * int(a == b))

c.case("SPECTRUM")
# The squared excitation polynomial must agree after converting the gap.
for offset in (-3, 0, 4):
    for amplitude in (0, 1, 2, 3):
        gap = 2 * c.z(amplitude)
        matrix = [[offset, gap], [gap, -offset]]
        c.eq(
            c.mm(matrix, matrix),
            c.sm(offset * offset + 4 * c.z(amplitude) * amplitude, unit),
        )
        if amplitude:
            c.ne(gap, c.z(amplitude))

c.case("VACUUM")
for coefficient in (-3, 5):
    for sign in (-1, 1):
        stress = c.sm(sign * coefficient, metric)
        mixed = c.mm(metric, stress)
        c.eq(mixed, c.sm(sign * coefficient, c.eye(4)))
        c.eq(stress[0][0], sign * coefficient)
        c.eq(stress[1][1], -sign * coefficient)

c.case("STABILIZER")
# Enumerate scalar and pair stabilizers on the grid of sixths. These are finite tests.
for a in range(6):
    for b in range(6):
        # Compare each quotient and remainder decomposition in all five evaluators.
        for weight, value in [
            ([3, 0], 3 * a),
            ([2, 2], 2 * (a + b)),
            ([2, -2], 2 * (a - b)),
        ]:
            n, r = divmod(value, 6)
            c.eq(c.dot(weight, [c.z(a), c.z(b)]), 6 * c.z(n) + r)
        fixed = (3 * a) % 6 == 0 and (2 * a + 2 * b) % 6 == 0
        c.eq(int(fixed), int(a == 2 * b % 6))
        c.eq(int(fixed and (2 * (a - b)) % 6 == 0), int(a == 0 and b in (0, 3)))

# Only the stationary auxiliary value reproduces the quartic term.
c.case("AUXILIARY")
for g in (-3, -1, 1, 2):
    for bilinear in (-2, 0, 3):
        coupling = c.z(g)
        value = c.z(bilinear)
        stationary = -2 * coupling * value

        def trial(s, G, O):
            return -(s * s) / (4 * G) - s * O

        c.eq(trial(stationary, coupling, value), coupling * value * value)
        c.ne(trial(stationary + 1, coupling, value), coupling * value * value)
c.write_program()
c.verify("build/program.txt")
