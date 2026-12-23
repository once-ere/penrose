"""Independent symbolic derivation. Run from physics/vacuum with assertions enabled."""
import itertools
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

if not __debug__:
    raise RuntimeError("Assertions required")
x,y,u,w,dx,dy,du,dw,gamma = s.symbols("x y u w dx dy du dw gamma", real=True)
a,b,v,z,g,h = s.symbols("a b v z g h", positive=True)
A = s.Matrix([[3,0],[2,2]])
C = s.diag(g,h)
r = s.Matrix([x,y])
connection = s.Matrix([u,w])
H = A*C*connection
V = (a*(x*x-v*v)**2+b*(y*y-z*z)**2)/4
# The sum of two nonnegative squares is zero exactly on their common zero set.
assert s.solve([x*x-v*v,y*y-z*z],(x,y)) == [(-v,-z),(-v,z),(v,-z),(v,z)]
for R,k,c in ((x,a,v),(y,b,z)):
    assert s.factor(V.diff(R)-k*R*(R**2-c**2)) == 0
    assert set(s.solve(V.diff(R),R)) == {-c,0,c}
    assert s.expand(V.diff(R,2)-k*(3*R**2-c**2)) == 0
assert V.diff(x,y)==0
for X,Y in itertools.product((0,v),(0,z)):
    subs = {x:X,y:Y}
    print("VD01", X,Y, "V",V.subs(subs),"curvatures",V.diff(x,2).subs(subs),V.diff(y,2).subs(subs))

# The same spatial energy is obtained by squaring the covariant gradients.
M = C*A.T*s.diag(x**2,y**2)*A*C
U = V+sum((r[j]*H[j])**2 for j in range(2))/2
assert s.expand(U-V-(connection.T*M*connection)[0]/2)==0
assert s.factor(M.det())==36*g*g*h*h*x*x*y*y
assert M[0,0].expand()==9*g*g*x*x+4*g*g*y*y
print("VD02 mass matrix", M, "determinant", s.factor(M.det()))
# Smith factors classify the stabilizer of every nonempty set of active rows.
for rows in ([0],[1],[0,1]):
    D = smith_normal_form(A[rows,:],domain=s.ZZ)
    print("VD02 active", rows,"circle dimension",2-D.rank(),"invariants",list(D.diagonal()))
assert A*A.inv()==s.eye(2) and A.det()==6
assert A.inv()*6 == s.Matrix([[2,0],[-2,3]])
sol = [(i,j) for i,j in itertools.product(range(6),repeat=2)
       if all(k%6==0 for k in A*s.Matrix([i,j]))]
assert sorted(sol)==sorted([((2*m)%6,m) for m in range(6)])
assert [(i-j)%6 for i,j in [(2,1),(-2,-1),(4,2)]]==[1,5,2]
assert sorted((i-j)%6 for i,j in sol if (2*i-2*j)%6==0)==[0,3]
print("VD02 solutions in sixths",sol,"spinor residues 1 5 pair 2 preserved powers 0 3")

# Check Gauss sources, transverse components and Euler equations in temporal gauge.
alpha,beta = s.symbols("alpha beta", real=True)
for R,dR,angle in [(x,dx,alpha),(y,dy,beta)]:
    field,rate = [val*s.exp(s.I*angle)/s.sqrt(2) for val in (R,dR)]
    assert s.simplify(s.conjugate(field)*rate-field*s.conjugate(rate))==0
    assert s.simplify(rate*s.conjugate(rate)-dR**2/2)==0
assert (M*s.zeros(2,1)).is_zero_matrix
Q = s.Matrix([x,y,u,w])
dQ = s.Matrix([dx,dy,du,dw])
E = dQ.dot(dQ)/2+U
force = s.Matrix([x*(a*(v*v-x*x)-H[0]**2),y*(b*(z*z-y*y)-H[1]**2),*(-M*connection)])
assert (s.Matrix([U.diff(i) for i in Q])+force).applyfunc(s.expand).is_zero_matrix
assert s.expand(sum(E.diff(i)*j for i,j in zip(Q,dQ))+dQ.dot(force-gamma*dQ)+gamma*dQ.dot(dQ))==0
assert force[0].subs(x,0)==force[1].subs(y,0)==0
assert force.subs(dict.fromkeys(Q,0)).is_zero_matrix
# Verify the barrier inequality algebra and the only equilibria away from axes.
assert V.subs(x,0)-a*v**4/4 == b*(y*y-z*z)**2/4
assert V.subs(y,0)-b*z**4/4 == a*(x*x-v*v)**2/4
assert s.solve(force[2:],(u,w))=={u:0,w:0}
assert s.expand(U.subs({a:1,b:1,v:1,z:1,g:s.Rational(1,2),h:s.Rational(1,2)})-
                ((x*x-1)**2+(y*y-1)**2)/4-((3*u*x/2)**2+((u+w)*y)**2)/2)==0
t = s.symbols("t",real=True)
path = s.sqrt(2)/s.cosh(t)
assert s.simplify(path.diff(t,2)-path+path**3)==0
print("VD03 temporal sources 0 0, transverse force 0 0, energy identity residual 0")
print("VD03 axis forces 0 0, barriers",a*v**4/4,b*z**4/4,"separatrix residual 0")
