"""Algebraic certificate for the positive, decaying Newtonian sphere.

There is no new numerical integration. Construct rational polynomials in
one global variable and bound their defects by integer arithmetic. The
separate verifier needs only the coefficient lists, not their construction.
"""

from fractions import Fraction as F
from math import comb
from pathlib import Path

Q = 10**65
N = 610
centers = [-918579774, -918579770]


def make(center):
    # Match coefficients of the transformed differential equations,
    # rounding down at each coefficient. No convergence assumption is used.
    U = [Q]
    V = [center * Q // 10**9]
    uv = []
    uu = []
    for j in range(N):
        uv.append(sum(x * y for x, y in zip(U, reversed(V), strict=True)))
        uu.append(sum(x * y for x, y in zip(U, reversed(U), strict=True)))
        for X, prod in [(U, uv), (V, uu)]:
            target = 36 * sum(comb(3, k) * prod[j - k] for k in range(min(j, 3) + 1))
            rem = 2 * j * (2 * j - 1) * X[j]
            for k in range(1, min(4, j) + 1):
                h = j - k
                rem += (
                    2
                    * (-1) ** k
                    * comb(4, k)
                    * ((h + 1) * (2 * h + 3) * X[h + 1] + h * (2 * h - 1) * X[h])
                )
            X.append((target - rem * Q) // (2 * (j + 1) * (2 * j + 3) * Q))
    return U, V


def product(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for k, c in enumerate(a):
        for j, d in enumerate(b):
            out[j + k] += c * d
    return out


def outward(poly, t):
    # Bound the sum of absolute monomials with integer ceilings.
    p, q = t.numerator, t.denominator
    total = 0
    for v in reversed(poly):
        total = (total * p + q - 1) // q + abs(v)
    return total


def residual(X, A, B):
    # Numerator after multiplying the physical residual by 36(1+t)^3 Q^2.
    lap = [0] * len(X)
    for j, x in enumerate(X):
        if j > 0:
            lap[j - 1] += 2 * j * (2 * j + 1) * x
        lap[j] += 2 * j * (2 * j - 1) * x
    rhs = product([36, 108, 108, 36], product(A, B))
    for j, x in enumerate(product(lap, [1, -4, 6, -4, 1])):
        rhs[j] -= Q * x
    bound = outward(rhs, F(69, 100))
    if 10**38 * bound >= 36 * Q**2:
        raise ValueError("Polynomial residual")
    return bound / (36 * Q**2)


def mesh(X):
    # Floor Horner evaluation at k/1000 differs by less than 4/Q.
    for k in range(691):
        total = 0
        for a in reversed(X):
            total = total * k // 1000 + a
        yield total


def at(X, s):
    # Exact simultaneous evaluation of a polynomial and its derivative.
    t = s * s
    value = deriv = 0
    for c in reversed(X):
        deriv = deriv * t + value
        value = value * t + c
    return value / Q, deriv * 2 * t * (1 - t) / ((1 + t) * Q)


def radius(s):
    return 6 * s / (1 - s * s)


points = [F(3, 5), F(605466, 10**6), F(605472, 10**6), F(4, 5), F(83, 100)]


def verify(n):
    U, V = candidates[n]
    assert U[0] == Q and V[0] == centers[n] * Q // 10**9
    err = max(residual(U, U, V), residual(V, U, U))
    for X in (U, V):
        derivative = [j * v for j, v in enumerate(X)][1:]
        assert outward(derivative, F(69, 100)) < 150 * Q
        assert outward(derivative, F(36, 100)) < 18 * Q
        assert max(map(abs, mesh(X))) < 11 * Q // 10
    assert min(list(mesh(U))[:361]) > Q // 25
    assert 3**34 * 10**20 < 10**38
    rows = []
    for s in points:
        r = radius(s)
        u, ru = at(U, s)
        v, rv = at(V, s)
        rows.append((r, r * u, u + ru, v, r * rv))
    # Margins of 1e-12 dominate accumulated analytic error, even for r^2 v'.
    margin = F(1, 10**12)
    assert rows[0][3] > F(1, 3) + margin and rows[4][0] < 17
    assert rows[3][3] > F(7, 10) + margin
    assert margin < rows[3][1] < F(6, 10000) - margin
    assert F(3468255, 10**6) + margin < rows[3][4] < F(34682565, 10**7) - margin
    if n == 0:
        assert rows[4][1] < -margin
    else:
        assert min(rows[4][1:3]) > margin
    assert rows[1][4] + margin < F(99, 100) * F(3468255, 10**6)
    assert rows[2][4] - margin > F(99, 100) * F(3468257, 10**6)
    print("RADIUS Central potential and maximum residual bound", centers[n] / 1e9, err)
    return rows


candidates = [make(c) for c in centers]
if not __debug__:
    raise RuntimeError("Enable assertions")
out = Path("build/rational.txt")
out.write_text(
    "".join(
        " ".join(map(str, row)) + "\n"
        for row in zip(*[p for pair in candidates for p in pair], strict=True)
    )
)
rows = [r for n in range(2) for r in verify(n)]
assert F(34682565, 10**7) + F(6, 10000) ** 2 / (2 * F(4, 5)) < F(3468257, 10**6)
assert F(99457, 10000) < rows[1][0] * F(3468255, 10**6) / 2
assert rows[2][0] * F(3468257, 10**6) / 2 < F(99460, 10000)
Path("build/probes-python.txt").write_text(
    "".join(" ".join(format(float(x), ".16g") for x in row) + "\n" for row in rows)
)
print(
    "RADIUS Product strictly between 9.9457 and 9.9460 for the normalized decaying solution."
)
