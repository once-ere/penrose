"""Two spatial sites with four components each and two quantized link fluxes.
Only the total occupation two sector is needed. Tensor multiplication is
performed before projection, so failure of a Gauss law cannot be hidden by
throwing away states at the outset. The spinor basis is the Dirac basis.
"""
from itertools import combinations, product
import sympy as s
from gauge import dark,zero,require

def charges(row):
    """The left and right sites each have static background weight -n."""
    occ,a,b=row
    count=sum(k<4 for k in occ)-1
    return (a-count,b+count,-a+count,-b-count)

def transported(occ,dest,source):
    """Apply f^dagger_dest f_source in canonically ordered mode indices."""
    if source not in occ or dest in occ:return None
    other=next(k for k in occ if k!=source)
    sign=(-1)**(int(other<source)+int(other<dest))
    return tuple(sorted([dest,other])),sign

def link(cut=2,mass=2,contact=1,hopping=1,stiffness=1,wrong=False):
    """Return the basis and an exact sparse Hamiltonian.
    A link shift past the cutoff is set to zero, never wrapped periodically.
    """
    if cut<1:raise ValueError("flux cutoff must be positive")
    rows=[(o,a,b) for o in combinations(range(8),2)
          for a,b in product(range(-cut,cut+1),repeat=2)]
    ids={r:i for i,r in enumerate(rows)}
    terms={}
    for col,(occ,a,b) in enumerate(rows):
        signs=[1 if k%4<2 else -1 for k in occ]
        pair=signs[0]*signs[1] if occ[0]//4==occ[1]//4 else 0
        terms[col,col]=mass*sum(signs)+contact*pair+s.Rational(stiffness,2)*(a*a+b*b)
        # The right-to-left hop raises flux A and lowers B. Its adjoint
        # implements the reverse hop, including the imaginary coefficient.
        for j,k in product(range(4),repeat=2):
            entry=dark.alpha[0][j,k]
            if entry==0:continue
            moved=transported(occ,j,k+4)
            if not moved:continue
            new,sign=moved
            dest=ids.get((new,a+1,b+(1 if wrong else -1)))
            if dest is None:continue
            terms[dest,col]=-s.I*hopping*sign*entry
            terms[col,dest]=s.I*hopping*sign*entry
    return rows,s.SparseMatrix(len(rows),len(rows),terms)

def verify():
    rows,H=link()
    require(len(rows)==700 and H==H.H,"dimension or adjoint")
    physical=[i for i,row in enumerate(rows) if not any(charges(row))]
    require(len(physical)==28,"Gauss constraints")
    # Compare every nonzero matrix entry with all four diagonal generators.
    def defects(A):
        return [sum(charges(rows[i])[j]!=charges(rows[k])[j] for i,k in A.todok())
                for j in range(4)]
    require(defects(H)==[0]*4,"gauge violation")
    bad=defects(link(wrong=True)[1])
    require(bad[0]==bad[2]==0 and bad[1]>0 and bad[3]>0,"failed negative control")
    print("DG09 sector",len(rows),"physical",len(physical),"wrong-sign violations",*bad)
    projection=H.extract(physical,physical)
    short,small=link(1)
    indices=[i for i,row in enumerate(short) if not any(charges(row))]
    require(projection==small.extract(indices,indices),"physical cutoff dependence")
    require(projection!=s.diag(*projection.diagonal()),"missing transport")
    moments=[s.trace(projection**j) for j in range(1,5)]
    print("DG10 physical traces",*moments,"and equal projections for cutoffs 1 and 2")
    # The whole characteristic polynomial checks much more than four moments.
    z=s.Symbol("z")
    poly=projection.charpoly(z).as_expr()
    zero(poly-z**14*(z**2-20)**4*(z**3-4*z**2-16*z+8)**2)
    print("DG11 characteristic polynomial coefficients", *s.Poly(poly,z).all_coeffs())
    return projection
if __name__=="__main__":verify()
