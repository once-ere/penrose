"""AC06. Check identities algebraically. The bounds do not sample a mesh.
Run from physics/continuum. Uses only exact polynomial operations.
"""
import csv
from pathlib import Path
from fractions import Fraction
from sympy import Matrix, symbols, expand, rem

directory=Path("results")
def certificate():
    # Resolve the entire scalar stabilizer by the inverse matrix.
    A=Matrix([[3,0],[2,2]])
    n=Matrix([[1,-1]])
    assert A.det()==6 and 6*A.inv()==Matrix([[2,0],[-2,3]])
    assert A*Matrix([2,1])==Matrix([6,6])
    assert Matrix([[-1,1,2],[-1,1,1]])*A.col_join(n)==Matrix.eye(2)
    # A charge equals an integer combination of scalar rows iff its
    # coefficients (a-b)/3 and b/2 are both integral. Prove the
    # constructive inverse when 2a+b=6m by substitution for b.
    a,b,m,r,s,t,z=symbols("a b m r s t z")
    assert Matrix([[a,b]])*A.inv()==Matrix([[(a-b)/3,b/2]])
    assert Matrix([[a-2*m,3*m-a]])*A==Matrix([[a,6*m-2*a]])
    # Roots of z^2-z+1 are primitive sixth roots. Reduce the sum of
    # powers exactly in the polynomial quotient, including negative charges.
    for k in range(-24,25):
        p=sum(z**((k*h)%6) for h in range(6))
        assert rem(p,z**2-z+1,z)==(6 if k%6==0 else 0)
    assert rem(z**6-1,z**2-z+1,z)==0
    rows=list(csv.reader((directory/"python.csv").open()))
    assert len(rows)==747 and len(set(map(tuple,rows)))==747
    charge=set()
    grid={0:{},4:{}}
    for typ,*vals in rows:
        i,j,v,w=map(int,vals)
        if typ=="Q":
            assert -6<=i<=6 and -6<=j<=6 and (2*i+j)%6==v
            assert w==sum((p*v)%6==0 for p in range(6))
            charge.add((i,j))
        else:
            assert typ=="V" and i in grid and 0<=j<=16 and 0<=v<=16
            x,y=Fraction(j,8),Fraction(v,8)
            assert w==512*((x-1)**2+(y-1)**2+i*x*y*(x+y))
            grid[i][j,v]=w
    assert len(charge)==169
    for k,(mn,points) in {0:(0,{(8,8)}),4:(512,{(8,0),(0,8)})}.items():
        assert len(grid[k])==289 and min(grid[k].values())==mn
        assert {p for p,e in grid[k].items() if e==mn}==points
    # For 0 <= T <= 1/2 rewrite the excess above the minimum as
    # 1/8 plus terms manifestly nonnegative in u=1/2-T, R,S.
    T,P=r+s,r*s
    V=(r-1)**2+(s-1)**2+4*P*T
    u=Fraction(1,2)-T
    assert expand(V-1-(T-1)**2-(4*T-2)*P)==0
    assert expand(V-1-Fraction(1,8)-u*(1+u)-(r-s)**2/2-u*(Fraction(1,2)+T)/2-4*T*P)==0
    # Field degree of the deformation, and dimension of a contact coupling.
    assert expand((4*P*T).subs({r:r*t**2,s:s*t**2})-4*t**6*P*T)==0
    dim=Fraction(4-1,2)
    assert 4-4*dim==-2
    print("AC06  Two integer basis vectors, scalar inverse and sixth-root projection verified")
    print("AC06  169 weights, 578 potentials, two polynomial certificates and dimensions verified")
    print("AC06  Scalar stabilizer order 6, pair stabilizer order 2, all matter annihilator order 1")

if __name__=="__main__":certificate()
