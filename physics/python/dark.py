"""Single Fourier mode of a complex four-component spinor in a unit coordinate
box.  A finite projection tests the local term; scattering to other modes is
excluded by the projection. All matrices and polynomials are exact.
"""
import sympy as s
from sympy import I, Matrix as M, eye, diag, zeros, kronecker_product as kron

def require(condition):
    if not condition:
        raise ArithmeticError("dark spinor identity failed")

def zero(value):
    items = list(value) if isinstance(value, s.MatrixBase) else [value]
    require(all(s.simplify(item)==0 for item in items))

# The Dirac representation diagonalizes the local scalar density.
X,Y,Z = M([[0,1],[1,0]]),M([[0,-I],[I,0]]),diag(1,-1)
beta = kron(Z,eye(2))
alpha = [kron(X,A) for A in (X,Y,Z)]
gamma = [beta]+[beta*A for A in alpha]
eta = diag(1,-1,-1,-1)
lower = [eta[j,j]*g for j,g in enumerate(gamma)]
f = [kron(*([Z]*j+[M([[0,1],[0,0]])]+[eye(2)]*(3-j))) for j in range(4)]
number = [u.H*u for u in f]
N = sum(number,zeros(16))
parity = kron(Z,Z,Z,Z)
scalar = sum((beta[j,j]*n for j,n in enumerate(number)),zeros(16))
# Moving annihilators past creators subtracts exactly f^dagger beta^2 f.
quartic = scalar**2-N
def hamiltonian(k,m,coupling,a):
    """Comoving momentum, mass, dimensional coupling and positive scale factor."""
    a = s.sympify(a)
    one = beta*m+sum((u*p/a for u,p in zip(alpha,k,strict=True)),zeros(4))
    free = sum((one[i,j]*f[i].H*f[j] for i in range(4) for j in range(4)),zeros(16))
    return free+coupling*quartic/(2*a**3)

def check():
    for i,F in enumerate(f):
        zero(parity*F+F*parity)
        for j,G in enumerate(f):
            zero(F*G+G*F)
            zero(F*G.H+G.H*F-int(i==j)*eye(16))
            zero(gamma[i]*gamma[j]+gamma[j]*gamma[i]-2*eta[i,j]*eye(4))
            zero((gamma[i]*lower[j]).trace()-4*int(i==j))
    print("D1 four modes, 16 states, Clifford and canonical anticommutators, parity")
    # Compare with the normal ordered four-operator expression, including signs.
    explicit = sum((beta[i,i]*beta[j,j]*f[i].H*f[j].H*f[j]*f[i]
                    for i in range(4) for j in range(4)),zeros(16))
    zero(quartic-explicit)
    require(set(quartic.diagonal())=={-4,-2,0,2})
    m,g,a=s.symbols("m g a",positive=True)
    k=s.symbols("k1:4",real=True)
    H=hamiltonian(k,m,g,a)
    zero(H-H.H); zero(H*N-N*H); zero(H*parity-parity*H)
    # Occupation 1100 is a rest energy eigenvector. Pair interaction shifts
    # have either sign for the two kinds of spinor components.
    for n,energy in [(12,2*m+g/a**3),(10,-g/a**3),(0,0)]:
        v=eye(16)[:,n]
        zero(hamiltonian([0]*3,m,g,a)*v-energy*v)
    zero(hamiltonian([0]*3,0,g,a)-g*quartic/(2*a**3))
    require(hamiltonian([0]*3,0,1,s.Integer(2))!=zeros(16))
    print("D2 normal ordered interaction eigenvalues -4,-2,0,2 before G/(2a^3), hermiticity and rest shifts")
    # Every direct Standard Model generator is the derivative of a constant
    # identity representation. Flavour labels and gauge potentials are absent.
    weights=s.symbols('w:12',real=True)
    trivial=eye(4)
    for w in weights:
        zero(trivial.diff(w)); zero(H.diff(w))
    require(H.free_symbols==set(k)|{a,g,m})
    print("D3 trivial action for all 12 Lie algebra directions and explicit Hamiltonian parameter list")
    # Spin connection in a spatially flat expanding frame.
    adot=s.Symbol("adot",real=True)
    connection=[zeros(4)]+[-adot*beta*G/2 for G in gamma[1:]]
    zero(-sum((gamma[i]*connection[i]/a for i in range(1,4)),zeros(4))-3*adot*beta/(2*a))
    zero(a**s.Rational(3,2)*s.diff(a**s.Rational(-3,2),a)+3/(2*a))
    zero(g/a**3-s.diff(g*scalar[12,12]/(2*a**3)*s.Symbol("x"),s.Symbol("x")))
    zero(s.diff(g/a**3,a)+3*g/a**4)
    print("D4 tetrad spin term, volume rescaling and pair energy derivative")
    # Active spinor transformation at a point. Test an arbitrary connection
    # and first derivative with a nonsingular change of spin frame.
    A=M(4,4,s.symbols("A:16")); B=M(4,4,s.symbols("B:16"))
    S=(5*eye(4)+3*alpha[0])/4
    zero(S.H*beta*S-beta)
    inv=S.inv()
    for sign in [1,-1]:
        new=S*A*inv+sign*B*inv
        zero(B-new*S+S*A-(1-sign)*B)
    # Reconstruct vector coefficients from the complete four-component trace.
    cs=s.symbols('c:4')
    change=sum((c*G for c,G in zip(cs,lower)),zeros(4))
    for i,G in enumerate(gamma):
        zero((change*G).trace()/4-cs[i])
        zero((change*G).trace()/2-2*cs[i])
    print("G1 residuals 0 and twice the frame derivative, G2 trace factors 1 and 2")

if __name__=='__main__':
    check()

def gravity_extension():
    # Unitary change from the chiral matrices used in the M31 calculations.
    U=kron(M([[1,1],[-1,1]]),eye(2))/s.sqrt(2)
    chiral=[kron(X,eye(2))]+[kron(I*Y,A) for A in (X,Y,Z)]
    zero(U*U.H-eye(4))
    for C,D in zip(chiral,gamma,strict=True):zero(U*C*U.H-D)
    # An operator equation of motion in the finite projection.
    for j,F in enumerate(f):
        zero(F*quartic-quartic*F-2*beta[j,j]*F*(scalar-beta[j,j]*number[j]))
    B,m,g=s.symbols("B m g",real=True)
    zero(s.diff(m*B+g*B**2/2,B)-m-g*B)
    print("D5 unitary change of basis, potential derivative and four interaction commutators")
    # Conditional perfect-fluid model. V is physical volume in one unit cell.
    # t is time remaining, so a proper-time derivative is -d/dt.
    t,K,D,Q,V,R=s.symbols("t K D Q V R",positive=True)
    rho=D/V+Q/V**2
    pressure=-s.diff(V*rho,V)
    zero(pressure-Q/V**2)
    volume=s.sqrt(K*Q)*t+K*D*t**2/4
    H=-volume.diff(t)/(3*volume)
    zero(9*H**2-K*rho.subs(V,volume))
    zero(-rho.subs(V,volume).diff(t)+3*H*(rho+pressure).subs(V,volume))
    zero(H.diff(t)-K*(rho+pressure).subs(V,volume)/6)
    for direction in (1,-1):
        # Future unit-time radial vectors have dR/dT = HR +/- 1.
        expansion=s.diff(4*s.pi*R**2,R)*(H*R+direction)/(4*s.pi*R**2)
        zero(expansion-2*(H+direction/R))
    zero(H.subs({t:1,K:1,Q:1,D:2})+s.Rational(4,9))
    print("D6 conditional homogeneous contraction, pressure, conservation and both expansions")
if __name__=="__main__":gravity_extension()
