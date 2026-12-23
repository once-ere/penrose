"""Direct character comparison for five native implementations.
The first four columns are a,b,j,k. The next ten record the two opposite
residues, order, test phase, two scalar phases, common stabilizer indicator,
two propagator numerator coefficients, and constant denominator coefficient.
"""
from itertools import product
from pathlib import Path
from gauge import mass_matrix,g1,g2,v1,v2,charges,n,tag,require
from sympy import Matrix, Rational, eye, Symbol

D=4*mass_matrix().subs({g1:Rational(1,2),g2:Rational(1,2),v1:1,v2:1})
z=Symbol('z')
adj=(z*eye(2)+D).adjugate()

def gauge(a,b,j,k):
    v=Matrix([a,b]);angles=Matrix([j,k])
    phase=charges*angles%6
    poly=(v.dot(adj*v)).expand()
    order=next(h for h in range(1,7) if tag(h*a,h*b)==0)
    return [tag(a,b),tag(-a,-b),order,v.dot(angles)%6,*phase,int(phase==Matrix([0,0])),
            poly.coeff(z),poly.subs(z,0),D.det()]

def main():
    records=[]
    for a,b,j,k in product(range(-3,4),range(-3,4),range(6),range(6)):
        out=gauge(a,b,j,k)
        # A discrete transformation in the stabilizer must give the
        # character of the corresponding power of the generator.
        if out[6]:require(out[3]==k*out[0]%6,'stabilizer character')
        records.append(','.join(map(str,[a,b,j,k,*out])))
    require(len(records)==1764,'wrong size')
    require(gauge(1,-1,2,1)==[1,5,6,1,0,0,1,2,25,36],'spinor benchmark')
    Path('results/characters-python.csv').write_text('\n'.join(records)+'\n')
if __name__=='__main__':main()
