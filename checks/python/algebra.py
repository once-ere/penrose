"""Exact conventions for the 104 M31 checks. All functions operate over Q(i)
or a symbolic extension. A tuple represents algebra coefficients, never a spinor.
"""
import sympy as s
from sympy import I, Matrix as M, Rational as R, eye, zeros, diag, kronecker_product as tensor
from itertools import product, permutations
from functools import lru_cache

def unit(n,j):
    return tuple(s.Integer(i==j) for i in range(n))
e=[unit(8,i) for i in range(8)]
q=[unit(4,i) for i in range(4)]
def add(a,b): return tuple(x+y for x,y in zip(a,b,strict=True))
def scale(c,a): return tuple(c*x for x in a)
def sub(a,b): return add(a,scale(-1,b))
def bar(a): return (a[0],)+scale(-1,a[1:])
def star(a): return tuple(s.conjugate(x) for x in a)
def dag(a): return star(bar(a))
def dot(a,b): return sum(x*y for x,y in zip(a,b,strict=True))
def norm(a): return dot(a,a)
def inv(a): return scale(s.S.One/norm(a),bar(a))
def embed(a): return a+(0,)*4
def charge(a): return (0,)*4+a

# Hamilton product. The Cayley-Dickson extension fixes the order of both factors.
def mul(a,b):
    if len(a)==4:
        t,x,y,z=a
        u,i,j,k=b
        return (t*u-x*i-y*j-z*k,t*i+x*u+y*k-z*j,
                t*j+y*u+z*i-x*k,t*k+z*u+x*j-y*i)
    x,y=a[:4],a[4:]
    u,v=b[:4],b[4:]
    return sub(mul(x,u),mul(bar(v),y))+add(mul(v,x),mul(y,bar(u)))
def bracket(a,b): return sub(mul(a,b),mul(b,a))
def assoc(a,b,c): return sub(mul(mul(a,b),c),mul(a,mul(b,c)))
def jac(a,b,c,B=bracket):
    return add(add(B(B(a,b),c),B(B(b,c),a)),B(B(c,a),b))
def moufang(a,b,c,m=mul):
    # Each ordered pair compares the two parenthesizations of a distinct law.
    return [(m(a,m(b,m(a,c))),m(m(m(a,b),a),c)),
            (m(m(m(c,a),b),a),m(c,m(a,m(b,a)))),
            (m(m(a,b),m(c,a)),m(m(a,m(b,c)),a))]
def malcev(a,b,c,d,B=bracket):
    # Polarize the repeated first argument of the Malcev identity.
    return sub(add(jac(a,b,B(d,c),B),jac(d,b,B(a,c),B)),
               add(B(jac(a,b,c,B),d),B(jac(d,b,c,B),a)))
def linear(f,basis=e):
    return M.hstack(*(M(f(a)) for a in basis))
def action(g,v,x):
    return mul(mul(g,x[:4]),bar(g))+mul(mul(v,x[4:]),bar(g))
def D(u,x): return bracket(u,x[:4])+scale(-1,mul(x[4:],u))
def V(u,x): return (0,)*4+mul(u,x[4:])
def comm(A,B): return A*B-B*A

# Fixed Pauli and chiral conventions. Spatial Pauli subscripts label matrices.
P=[eye(2),M([[0,1],[1,0]]),M([[0,-I],[I,0]]),diag(1,-1)]
eps=I*P[2]
eta=diag(1,-1,-1,-1)
def mat(b): return b[0]*P[0]-I*sum((b[j]*P[j] for j in range(1,4)),zeros(2))
def coeff(A): return (A.trace()/2,)+tuple(I*(p*A).trace()/2 for p in P[1:])
def event(x): return (x[0],)+scale(I,tuple(x[1:]))
def coords(x): return (x[0],)+scale(-I,x[1:])
def lor(g):
    A=mat(g)
    return M(4,4,lambda j,k:((P[j]*A*P[k]*A.H).trace()/2).expand())
def spin(g): return diag(mat(star(g)),mat(g))
def gen(u): return diag(-mat(u).H,mat(u))
def vector(u):
    return linear(lambda z:coords(add(mul(u,event(z)),mul(event(z),dag(u)))),q)
def generator(a,b):
    return M(4,4,lambda r,c: int(r==a)*eta[b,c]-int(r==b)*eta[a,c])
gamma=[tensor(P[1],P[0])]+[tensor(eps,p) for p in P[1:]]
chi=I*gamma[0]*gamma[1]*gamma[2]*gamma[3]
C=I*gamma[2]*gamma[0]
sing=C*chi
J=[scale(R(1,2),a) for a in q[1:]]
K=[scale(I,a) for a in J]
def slash(k): return sum((gamma[j]*eta[j,j]*k[j] for j in range(4)),zeros(4))
def pauli(k): return sum((P[j]*k[j] for j in range(4)),zeros(2))
def pair(k,m):
    # The two columns implement both spin states. The lower sign selects v.
    X=(pauli(eta*k)+m*eye(2))/s.sqrt(2*(k[0]+m))
    Y=(pauli(k)+m*eye(2))/s.sqrt(2*(k[0]+m))
    return X,Y,X.col_join(Y),X.col_join(-Y)
def polar(n,a,b,E,p,m):
    return M([0,*(-(a+I*b)/s.sqrt(2))]),M([p,*(E*n)])/m,M([0,*((a-I*b)/s.sqrt(2))])
def outer(vectors): return sum((v*v.H for v in vectors),zeros(4))
def cross(n):
    a,b,c=n
    return M([[0,-c,b],[c,0,-a],[-b,a,0]])
def block(t,u,v,A): return M([[t]]).row_join(u.T).col_join(v.row_join(A))
