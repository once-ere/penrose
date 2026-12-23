"""VD12. Independent polynomial and operator checks for the deductions."""
from fractions import Fraction
from math import comb, factorial
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")
a,b,k,p,q,x,y,l,m = s.symbols("a b k p q x y l m")
A = s.Matrix([[3,0],[2,2]])
assert (A*(-A.inv()*s.Matrix([x,y]))+s.Matrix([x,y])).is_zero_matrix
delta = a*b-k*k
cost = a*x*x+b*y*y+2*k*x*y-2*p*x-2*q*y
gx,gy = a*x+k*y-p,b*y+k*x-q
assert s.cancel(cost.subs({x:x+l,y:y+m})-cost-2*(l*gx+m*gy)-
                ((a*l+k*m)**2+delta*m*m)/a)==0
assert gx.subs({x:p/a,y:0})==gy.subs({x:0,y:q/b})==0
stationary = {x:(b*p-k*q)/delta,y:(a*q-k*p)/delta}
assert s.cancel(gx.subs(stationary))==s.cancel(gy.subs(stationary))==0
print("VD12 phase rotation residual 0 0, cost and stationary residuals 0")

# Construct polynomial coefficients without a special function library.
def polynomial(n):
    return [Fraction((-1)**i*comb(n,i),factorial(i)) for i in range(n+1)]+[0,0,0]


for j in range(160):
    lower = polynomial(j-1)
    current = polynomial(j)
    upper = polynomial(j+1)
    for i in range(j+2):
        # Acting on exp(-z/2) L_j gives diagonal 2i+1 and
        # contribution -2(i+1)^2 from the next monomial.
        assert (2*i+1)*current[i]-2*(i+1)**2*current[i+1]==(2*j+1)*current[i]
        assert (current[i-1] if i else 0)==(2*j+1)*current[i]-j*lower[i]-(j+1)*upper[i]
print("VD12 oscillator and coordinate recurrences passed for 0 through 159")
