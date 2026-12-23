"""Exact integer witnesses. A signed unit with index j is stored as ±(j+1)."""

from itertools import product

# A second implementation of the context table uses quaternion pairs.
mapping = [1, 2, 3, 5, 4, 7, -8, 6]


def quaternion(x, y):
    """Positive basis indices, possibly negative result in one-based storage."""
    if not x or not y:
        return x + y + 1
    if x == y:
        return -1
    return (1 if (y - x) % 3 == 1 else -1) * (7 - x - y)


def context(x, y):
    """Apply the four cases of the Cayley–Dickson rule."""
    i, j = abs(x) - 1, abs(y) - 1
    a, b = i % 4, j % 4
    if i < 4 and j < 4:
        q = quaternion(a, b)
    elif i < 4:
        q = quaternion(b, a)
    elif j < 4:
        q = quaternion(a, b) * (-1 if b else 1)
    else:
        q = quaternion(b, a) * (1 if b else -1)
    return (1 if x * y > 0 else -1) * (
        q + ((4 if q > 0 else -4) if (i < 4) != (j < 4) else 0)
    )


def verify(left, right):
    # The cyclic triples are translates of (1,2,4) modulo seven.
    if not left or not right:
        result = left + right + 1
    elif left == right:
        result = -1
    else:
        table = {}
        for t in range(7):
            a, b, c = (1 + (t + k) % 7 for k in (0, 1, 3))
            for i, j, k in ((a, b, c), (b, c, a), (c, a, b)):
                table[i, j], table[j, i] = k + 1, -k - 1
        result = table[left, right]
    image = (1 if result > 0 else -1) * mapping[abs(result) - 1]
    expected = context(mapping[left], mapping[right])
    if image != expected:
        raise ValueError((left, right, result))
    return result, image, expected


if __name__ == "__main__":
    for left, right in product(range(8), repeat=2):
        print(left, right, *verify(left, right))
