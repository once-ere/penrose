"""Exact examples for twistor incidence, curvature and trapped spheres.
Run with the project Python environment from physics/. No differential
equation solver is used in this module.
"""
import sympy as s
from sympy import I, Matrix as M, eye, diag, zeros, Rational as Q
from itertools import product
from functools import cache

def require(c):
    if not c:
        raise ArithmeticError("geometric check failed")
def zero(x):
    for term in (list(x) if isinstance(x,s.MatrixBase) else [x]):
        if s.simplify(s.trigsimp(term)) != 0:
            raise ArithmeticError(term)

def event(t,x,y,z):
    return M([[t+z,x-I*y],[x+I*y,t-z]])
def twistors():
    t,x,y,z,h=s.symbols('t x y z h',real=True)
    X=event(t,x,y,z)
    H=zeros(2).row_join(eye(2)).col_join(eye(2).row_join(zeros(2)))
    A=M([[1,I],[0,1]])
    U=eye(2).row_join(I*X).col_join(zeros(2).row_join(eye(2)))
    for S in [U,diag(A,A.H.inv()),U*diag(A,A.H.inv())]:
        zero(S.H*H*S-H);zero(S.det()-1)
    B=eye(2).row_join(eye(2)).col_join(eye(2).row_join(-eye(2)))/s.sqrt(2)
    zero(B.H*H*B-diag(1,1,-1,-1))
    # The incident two-plane carries homogeneous coordinates pi.
    L=(I*X).col_join(eye(2))
    zero(L.H*H*L);zero(X.det()-t*t+x*x+y*y+z*z)
    pi=M([1,I]);k=M([I,1]);K=k*k.H
    zero(K*pi);zero(K.det());zero((X+h*K)*pi-X*pi)
    Y=event(1,2,3,4)
    zero(L.row_join((I*Y).col_join(eye(2))).det()+(X-Y).det())
    # Pluecker coordinates of a line obey the Klein quadric equation.
    def minor(i,j):return L[[i,j],:].det()
    zero(minor(0,1)*minor(2,3)-minor(0,2)*minor(1,3)+minor(0,3)*minor(1,2))
    print('T1 signature, special unitary transformations, incidence, common ray and Klein quadric')
    # A holomorphic shear of two fibre coordinates preserves area. It is
    # only a local consistency test, not a global metric reconstruction.
    u,v,l=s.symbols('u v l',nonzero=True)
    patch=M([u,v+u**2/l])
    zero(patch.jacobian([u,v]).det()-1)
    zero(patch[1]-patch[0]**2/l-v)
    print('T2 local holomorphic shear and inverse')

class Curvature:
    """R^a_bcd = partial_c Gamma^a_db - partial_d Gamma^a_cb + products."""
    def __init__(self,coords,g):
        self.g,self.inv,self.coords=g,g.inv(),coords
    @cache
    def conn(self,i,j,k):
        G,X=self.g,self.coords
        return s.factor(sum(self.inv[i,l]*(G[l,k].diff(X[j])+G[l,j].diff(X[k])
                    -G[j,k].diff(X[l])) for l in range(4))/2)
    @cache
    def R(self,i,j,k,l):
        C,X=self.conn,self.coords
        return s.factor(C(i,l,j).diff(X[k])-C(i,k,j).diff(X[l])+
              sum(C(i,k,h)*C(h,l,j)-C(i,l,h)*C(h,k,j) for h in range(4)))
    @cache
    def ricci(self):
        return M(4,4,lambda i,j:s.factor(sum(self.R(k,i,k,j) for k in range(4))))
    @cache
    def schouten(self):
        Ric=self.ricci()
        return (Ric-self.g*(self.inv*Ric).trace()/6)/2
    @cache
    def Weyl(self,i,j,k,l):
        P=self.schouten();G=self.g
        return s.factor(self.R(i,j,k,l)-int(i==k)*P[j,l]+int(i==l)*P[j,k]
               +sum(self.inv[i,h]*(G[j,k]*P[h,l]-G[j,l]*P[h,k]) for h in range(4)))

def curvature():
    # Use mu=cos(theta) for a rational metric on an angular coordinate patch.
    v,r,mu,phi,m=s.symbols('v r mu phi m',real=True)
    F=1-2*m/r; coords=(v,r,mu,phi)
    g=diag(F,0,-r*r/(1-mu**2),-r*r*(1-mu**2));g[0,1]=g[1,0]=-1
    geom=Curvature(coords,g);rescaled=Curvature(coords,r*r*g)
    zero(geom.ricci());require(rescaled.ricci()!=zeros(4))
    for key in product(range(4),repeat=4):
        zero(geom.Weyl(*key)-rescaled.Weyl(*key))
    for i,j in product(range(4),repeat=2):
        zero(sum(rescaled.Weyl(k,i,k,j) for k in range(4)))
    # Multiply the mixed tensor by the three inverse metrics and one metric
    # using sparse contractions. Test curvature at nonzero mass and flat limit.
    inds=list(product(range(4),repeat=4))
    vals={key:geom.Weyl(*key) for key in inds if geom.Weyl(*key)!=0}
    square=sum(A*B*g[i,e]*geom.inv[j,f]*geom.inv[k,h]*geom.inv[l,t]
        for (i,j,k,l),A in vals.items() for (e,f,h,t),B in vals.items())
    zero(square-48*m**2/r**6)
    for val in vals.values():zero(val.subs(m,0))
    print('W1 all 256 mixed conformal components, traces, Ricci tensor, square 48 m^2/r^6')
    # Spherical future null normals with positive mutual inner product.
    L=M([1,F/2,0,0]);N=M([0,-1,0,0])
    zero(L.dot(g*L));zero(N.dot(g*N));zero(L.dot(g*N)-1)
    area=4*s.pi*r*r
    expansions=[s.cancel(area.diff(r)*p[1]/area) for p in [L,N]]
    zero(expansions[0]-F/r);zero(expansions[1]+2/r)
    for R,sign in [(1,-1),(2,0),(3,1)]:
        require([s.sign(q.subs({r:R,m:1})) for q in expansions]==[sign,-1])
    print("S1 normalized null pair, expansions at r/m=1,2,3 and flat limit")
    # First derivatives of a volume and two example deformation matrices.
    t=s.Symbol("t")
    for D,answer in [(diag(-1,-1,-1),-3),(diag(2,-1,-1),0)]:
        zero((eye(3)+t*D).det().diff(t).subs(t,0)-answer)
    print("W2 first derivatives of volume -3 and 0")
    # Complex vacuum plane wave. Check the first-pair Hodge eigenvalue
    # directly. The volume orientation is u,v,x,y and det(g)=-1.
    u,x,y=s.symbols('u x y')
    wave=diag((x+I*y)**2,0,-1,-1); wave[0,1]=wave[1,0]=1
    P=Curvature((u,v,x,y),wave)
    zero(P.ricci())
    def lower(i,j,k,l):return sum(wave[i,t]*P.R(t,j,k,l) for t in range(4))
    nz={key:lower(*key) for key in inds if lower(*key)!=0}
    require(bool(nz))
    def dual(i,j,k,l):
        return sum(s.LeviCivita(i,j,a,b)*P.inv[a,c]*P.inv[b,d]*value/2
                   for (c,d,k1,l1),value in nz.items() if (k,l)==(k1,l1)
                   for a,b in product(range(4),repeat=2))
    sign=s.simplify(dual(0,2,0,2)/lower(0,2,0,2))
    zero(sign**2+1)
    for key in inds:zero(dual(*key)-sign*lower(*key))
    print("T3 nonflat complex vacuum wave, Hodge eigenvalue",sign)

def petrov(coeff):
    """Binary quartic with affine variable z. Retain the root at infinity."""
    z=s.Symbol('z')
    poly=s.Poly(sum(s.binomial(4,i)*c*z**i for i,c in enumerate(coeff)),z)
    if poly.is_zero:return 'O'
    multiplicities=[e for f,e in poly.sqf_list()[1] for _ in range(f.degree())]
    if poly.degree()<4:multiplicities.append(4-poly.degree())
    return {(1,1,1,1):'I',(1,1,2):'II',(2,2):'D',(1,3):'III',(4,):'N'}[tuple(sorted(multiplicities))]

if __name__=='__main__':
    twistors();curvature()
    for coeff,label in [([1,0,0,0,1],"I"),([1,0,1,0,0],"II"),([0,0,1,0,0],"D"),
                        ([0,1,0,0,0],"III"),([1,0,0,0,0],"N"),([0]*5,"O")]:
        require(petrov(coeff)==label)
    print("W3 homogeneous quartics for all six Petrov types including infinity")
