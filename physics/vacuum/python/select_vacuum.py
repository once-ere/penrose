"""VD07. Exact energy comparison on every face of the positive quadrant."""
from fractions import Fraction
from itertools import product
from pathlib import Path


def selectVacuum(a: int, b: int, k: int, p: int, q: int):
    """Return scaled minimizing radii squared, denominator, rank and finite order."""
    delta = a*b-k*k
    if a <= 0 or b <= 0 or delta <= 0:
        raise ValueError("Positive definite quadratic form required")
    # A strictly convex quadratic has at most one minimum. Test the origin,
    # both faces and the unconstrained stationary point, omitting infeasible ones.
    points = [(0,0),(Fraction(p,a),0),(0,Fraction(q,b)),
              (Fraction(b*p-k*q,delta),Fraction(a*q-k*p,delta))]
    def cost(pt):
        x,y = pt
        return a*x*x+b*y*y+2*k*x*y-2*p*x-2*q*y
    x,y = min((pt for pt in points if min(pt)>=0),key=cost)
    # Independently certify stationarity for active variables and the one-sided
    # derivative condition on inactive coordinates.
    sx,sy = a*x+k*y-p,b*y+k*x-q
    assert min(sx,sy)>=0 and x*sx==y*sy==0
    den = a*b*delta
    return int(x*den),int(y*den),den,int(x>0)+int(y>0),(3 if x else 1)*(2 if y else 1)


def grid():
    for a,b,k in [(1,1,0)]+[(2,3,k) for k in range(-2,3)]:
        for p,q in product(range(-3,4),repeat=2):
            yield (a,b,k,p,q,*selectVacuum(a,b,k,p,q))


if __name__ == "__main__":
    with Path("results/minima-python.csv").open("w") as f:
        for record in grid():
            print(*record,sep=",",file=f)
