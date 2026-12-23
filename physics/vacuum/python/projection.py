"""VD15. Check the spatial Gauss term and the actual finite Fock projection."""
import sympy as s
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions required")
t = s.Symbol('t')
spatial = s.symbols("X Y Z")
for k in (1,2):
    connection = [s.Function(f"X{k}{j}")(t) for j in range(3)]
    assert sum(s.diff(A,t,x) for A,x in zip(connection,spatial))==0
print("VD15 spatial divergences 0 0")

# Fermion annihilation operators from an ordered occupation basis.
f = [s.zeros(16) for _ in range(4)]
for j,op in enumerate(f):
    for state in range(16):
        if state & (1<<j):
            parity = (state % (1<<j)).bit_count()
            op[state^(1<<j),state] = (-1)**parity
N = sum((op.T*op for op in f),s.zeros(16))
for i,j in product(range(4),repeat=2):
    assert f[i]*f[j].T+f[j].T*f[i]==int(i==j)*s.eye(16)
    assert (f[i]*f[j]+f[j]*f[i]).is_zero_matrix
assert N.diagonal()==s.Matrix([[state.bit_count() for state in range(16)]])
# Every number-conserving, normal ordered bilinear and quartic annihilates
# the zero occupation state. Include every ordering of component indices.
for length in (1,2):
    count = 0
    for indices in product(range(4),repeat=2*length):
        op = s.eye(16)
        for i,j in enumerate(indices):
            op *= f[j].T if i<length else f[j]
        assert (N*op-op*N).is_zero_matrix and op[:,0].is_zero_matrix
        count += 1
    print("VD15",count,"operators of degree",2*length,"commutator and vacuum action zero")
allowed = [(i,0,0) for i,n in enumerate(N.diagonal()) if n%6==0]
assert allowed==[(0,0,0)]
print("VD15 physical occupation state and angular momenta",allowed)
