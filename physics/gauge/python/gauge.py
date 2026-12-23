"""Two internal circle groups acting vectorially on one complex Dirac field.
All identities here use exact arithmetic. No integration or empirical fitting.
"""
from itertools import product
import sys
from pathlib import Path
import sympy as s
from sympy import I, Matrix as M, diag, eye, zeros, Rational as R

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'python'))
import dark

n=M([1,-1])                         # Both chiralities transform alike.
charges=M([[3,0],[2,2]])            # Rows refer to the two new complex scalars.
g1,g2,v1,v2=s.symbols('g1 g2 v1 v2',positive=True)
couplings=diag(g1,g2)
c=couplings*n
def tag(a,b):
    """Character of the surviving transformation in units of pi/3."""
    return (2*a+b)%6

def require(ok,context):
    if not ok:raise ArithmeticError(context)
def zero(obj):
    for q in (list(obj) if isinstance(obj,s.MatrixBase) else [obj]):
        require(s.simplify(q)==0,q)
def mass_matrix():
    rows=charges*couplings
    return rows.T*diag(v1**2,v2**2)*rows

def connection(x,spin):
    """D_mu = partial_mu + connection. x holds two lower-index potentials."""
    return -spin+I*c.dot(M(x))*eye(4)

def hamiltonian(k,m,G,a,fields):
    """The existing four-mode Hamiltonian in homogeneous external potentials.
    Each row of fields holds four covariant components X_0, X_1, X_2, X_3.
    """
    shifted=M(k)+M(fields)[:,1:].T*c
    return dark.hamiltonian(shifted,m,G,a)+c.dot(M(fields)[:,0])*dark.N

def continuum():
    # Evaluate first derivatives of a local change at an arbitrary point,
    # factoring out its common unit phase. The spin connection is arbitrary.
    d=M(s.symbols('d1 d2',real=True));X=M(s.symbols('A B',real=True))
    spin=M(4,4,s.symbols('s:16')); new=X-couplings.inv()*d
    residual=I*n.dot(d)*eye(4)+connection(new,spin)-connection(X,spin)
    zero(residual)
    wrong=I*n.dot(d)*eye(4)+connection(X+couplings.inv()*d,spin)-connection(X,spin)
    zero(wrong-2*I*n.dot(d)*eye(4));require(wrong!=zeros(4),'wrong sign undetected')
    for q in [n,charges.row(0).T,charges.row(1).T]:
        zero(q.dot(d)+(couplings*q).dot(new-X))
    # Curl of a gradient for each gauge parameter, checked on arbitrary functions.
    coords=s.symbols('t x y z')
    for phase in [s.Function(name)(*coords) for name in ('theta','phi')]:
        for x,y in product(coords,repeat=2):
            zero(s.diff(phase,x,y)-s.diff(phase,y,x))
    print('DG01 covariant derivatives, both curls, wrong-sign residual')
    # The symmetry is vectorial: every gamma matrix commutes with the phase.
    for q in n:
        for mat in dark.gamma:zero(q*eye(4)*mat-mat*q*eye(4))
        for op in dark.f:zero(q*(dark.N*op-op*dark.N+op))
        for mat in (dark.scalar,dark.quartic):
            zero(q*(dark.N*mat-mat*dark.N))
    for q in (n,-n):zero(q+(-q))
    print('DG02 equal chiral weights, occupation commutators and neutral bilinears')
    # Convert the right-handed field to a left-handed conjugate for anomalies.
    weights=(n,-n)
    for j in range(2):zero(sum(q[j] for q in weights))
    for i,j,k in product(range(2),repeat=3):
        zero(sum(q[i]*q[j]*q[k] for q in weights))
    require(sum(q[0]*q[1] for q in weights)==-2,'internal mixing trace')
    print('DG03 two linear and eight ordered cubic sums, internal mixed trace -2')
    # Test precisely the absence of established gauge terms in this ansatz.
    sm=s.symbols('background:12'); phases=eye(4)
    for b in sm:
        zero(phases.diff(b));zero(connection(X,spin).diff(b))
    # Simultaneous dark conjugation reflects both dark curvatures. It allows
    # their product and changes the sign of a term with one external field.
    P=diag(-1,-1,1);K=M([[1,s.Symbol('k'),0],[s.Symbol('k'),1,0],[0,0,1]])
    zero(P.T*K*P-K)
    for i in [0,1]:
        E=zeros(3);E[i,2]=E[2,i]=1
        zero(P.T*E*P+E);require(P.T*E*P!=E,'unprotected mixing')
    print('DG04 twelve trivial actions and conjugation selection on kinetic terms')
    # Charge lattice. Enumerate a complete denominator-six grid and verify
    # equality between the annihilator of the condensates and a cyclic orbit.
    require(charges.det()==6,'lattice index')
    unbroken={(i,j) for i,j in product(range(6),repeat=2)
              if all(x%6==0 for x in charges*M([i,j]))}
    require(unbroken=={(2*h%6,h) for h in range(6)},'residual subgroup')
    require([tag(*q) for q in [n,-n,*[charges.row(i) for i in range(2)]]]==[1,5,0,0],'tags')
    for a,b in product(range(-9,10),repeat=2):
        coeff=charges.T.inv()*M([a,b])
        require((tag(a,b)==0)==all(x.is_integer for x in coeff),'residue')
    zero(6*n-charges.T*M([4,-3]))
    print('DG05 order six, particle 1, conjugate 5, two scalars 0, 361 integer pairs')
    # Bilinear gauge mass matrix from second derivatives in the vector fields.
    V=sum(v**2*((charges*couplings*X)[i])**2/2 for i,v in enumerate((v1,v2)))
    M2=mass_matrix()
    zero(s.hessian(V,list(X))-M2);zero(M2.det()-36*g1**2*g2**2*v1**2*v2**2)
    # Radial masses for the chosen decoupled scalar potentials.
    h,v,L=s.symbols('h v L',positive=True)
    W=L*((v+h)**2-v**2)**2/4
    zero(W.diff(h).subs(h,0));zero(W.diff(h,2).subs(h,0)-2*L*v**2)
    print('DG06 vector mass Hessian, determinant and radial masses')
    # Exact benchmark, canonical internal kinetic matrix at the chosen scale.
    ref={g1:R(1,2),g2:R(1,2),v1:1,v2:1}
    mat=M2.subs(ref);vec=c.subs(ref);D=s.sqrt(145)
    vals=[(17+sign*D)/8 for sign in (-1,1)]
    projectors=[];strengths=[]
    for j,val in enumerate(vals):
        P=(mat-vals[1-j]*eye(2))/(val-vals[1-j])
        zero(P**2-P);zero(mat*P-val*P)
        weight=(vec.T*P*vec)[0]
        zero(weight-(R(1,4)+(-1)**j*2/D))
        require(val>0 and weight>0,'invalid pole')
        projectors.append(P);strengths.append(weight)
    zero(sum(projectors,zeros(2))-eye(2));zero(sum(strengths)-vec.dot(vec))
    r,mu=s.symbols('r mu',positive=True)
    kernel=s.exp(-mu*r)/(4*s.pi*r)
    zero(kernel.diff(r,2)+2*kernel.diff(r)/r-mu**2*kernel)
    zero(s.limit(-4*s.pi*r**2*kernel.diff(r),r,0)-1)
    print('DG07 masses squared',vals,'residues',list(map(s.simplify,strengths)),'radial Green function')
    # Regression against the prior Hamiltonian, plus a nonzero time and space shift.
    k=M([1,2,-1]);fields=M([[1,2,0,0],[0,0,0,2]])
    H0=dark.hamiltonian(k,3,1,2)
    zero(hamiltonian(k,3,1,2,zeros(2,4))-H0)
    H=hamiltonian(k,3,1,2,fields).subs(ref)
    zero(H-dark.hamiltonian([2,2,-2],3,1,2)-dark.N/2)
    zero(H-H.H);zero(H*dark.N-dark.N*H)
    require(H!=H0,'missing vertex')
    print('DG08 four-component Hamiltonian, gravitational scale, temporal and spatial shifts')
    return vals,strengths
if __name__=='__main__':continuum()

def ward():
    # Tree vertex identity for arbitrary lower-index momenta. Differentiating
    # the inverse free propagator obtains the vertex direction independently.
    p=s.symbols("p:4");k=s.symbols("k:4");m=s.Symbol("m")
    def inverse(values):
        return sum((v*gamma for v,gamma in zip(values,dark.gamma,strict=True)),zeros(4))-m*eye(4)
    S=inverse(p)
    for weight in c:
        flow=sum((k[i]*weight*S.diff(p[i]) for i in range(4)),zeros(4))
        zero(flow-weight*(inverse(M(p)+M(k))-S))
    print('DG13 both vector vertices, free inverse propagator difference')
if __name__=='__main__':ward()
