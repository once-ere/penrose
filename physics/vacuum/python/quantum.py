"""VD08 to VD10. Zero-mode constraint, coupled bound and scalar spectrum.
The spectral comparison holds both connections at zero. It is separate
from the trial-state bound in which all six spatial variables fluctuate.
"""
from pathlib import Path
import numpy as np
import sympy as s

out = Path("results")


def coupled():
    # Empty-mode normal ordering, four particle modes and no background charge.
    # The only possible angular momenta solve A^T l = -N n.
    A = s.Matrix([[3,0],[2,2]])
    n = s.Matrix([1,-1])
    labels = [-A.T.inv()*n*j for j in range(5)]
    assert [j for j,L in enumerate(labels) if all(x.is_integer for x in L)]==[0]
    assert list(labels[0])==[0,0]
    print("VD08 angular momenta for occupation 0..4", [tuple(L) for L in labels])
    B, rho, r = s.symbols("B rho r", positive=True)
    # Verify the kinetic operator via substitution, including the radial measure.
    f = s.Function("f")
    lap = s.diff(r*s.diff(f(r**2),r),r)/r
    assert s.simplify(lap-4*s.diff(rho*f(rho).diff(rho),rho).subs(rho,r*r))==0
    density = B**(B+1)*rho**B*s.exp(-B*rho)/s.gamma(B+1)
    def avg(expr):
        return s.simplify(s.expand_func(s.integrate(density*expr,(rho,0,s.oo))))
    assert avg(1)==1 and avg(1/rho)==1
    mean, second = avg(rho), avg(rho*rho)
    assert s.simplify(mean-1-1/B)==s.simplify(second-1-3/B-2/B**2)==0
    # Use the positive kinetic quadratic form in d rho.
    kinetic = s.simplify(2*rho/B*(s.diff(s.sqrt(density),rho)/s.sqrt(density))**2)
    assert s.simplify(kinetic-B*(rho-2+1/rho)/2)==0
    scalar = s.simplify(B*(mean-1)/2+B*(second-2*mean+1)/4)
    u = s.symbols("u",real=True)
    psi = (B/s.pi)**s.Rational(1,4)*s.exp(-B*u*u/2)
    assert s.integrate(psi**2,(u,-s.oo,s.oo))==1
    assert s.integrate(u*psi**2,(u,-s.oo,s.oo))==0
    width = s.integrate(u**2*psi**2,(u,-s.oo,s.oo))
    gauge_kin = s.integrate(psi.diff(u)**2,(u,-s.oo,s.oo))/(2*B)
    assert width==1/(2*B) and gauge_kin==s.Rational(1,4)
    trace = (A.T*A*mean/4).trace()
    total = s.expand(2*scalar+6*gauge_kin+3*B*trace*width/2)
    assert s.simplify(total-(99+67/B)/16)==0 and s.limit(4*total/B,B,s.oo)==0
    print("VD08 energy per scalar",scalar,"per coordinate kinetic",gauge_kin,
          "total",total,"mean square bound",4*total/B,"limit 0")


def grid(B, size, upper):
    # Finite volumes on cell centers. The flux through rho=0 is zero.
    # Place a zero ghost value one step beyond the last center.
    h = upper/size
    rho = h*(np.arange(size)+.5)
    flux = (2/(B*h))*np.arange(size+1)
    main = flux[1:]+flux[:-1]+B*(rho-1)**2/4
    H = np.diag(main)-np.diag(flux[1:-1],1)-np.diag(flux[1:-1],-1)
    values, vectors = np.linalg.eigh(H)
    v0 = vectors[:,0]
    assert np.linalg.norm(H@v0-values[0]*v0) < 1e-8
    prob = v0**2
    mean = rho@prob
    obs = np.array([values[0],values[1]-values[0],mean,(rho-mean)**2@prob])
    return obs, prob[(rho>.5)&(rho<1.5)].sum(), rho, prob/h


def spectra():
    rows = np.loadtxt(out/"radial-wolfram.csv",delimiter=",",skiprows=1)
    assert rows.shape==(8,6)
    measures, distributions = [], []
    for i,B in enumerate([1,4,16,64]):
        ref = rows[2*i+1,2:]
        assert np.array_equal(rows[2*i:2*i+2,:2],[[B,80],[B,160]])
        basis = abs(rows[2*i,2:]-ref).max()
        # Keep h matched while changing the artificial outer boundary.
        coarse, pc, _, _ = grid(B,512,16)
        fine, pf, rho, density = grid(B,1024,16)
        wide, pw, _, _ = grid(B,1280,20)
        extrapolated = (4*fine-coarse)/3
        delta = abs(extrapolated-ref).max()
        edge = abs(wide-fine).max()
        print("VD10", B, "basis", basis,"outer",edge,"fine",abs(fine-ref).max(),
              "extrapolated",delta,"interval",pc,pf,pw)
        assert basis < 1e-8 and edge < 1e-6 and delta < 1e-5
        assert abs(pf-pw) < 1e-6 and abs(pc-pf)<1e-3
        measures.append([B,*coarse,*fine,*extrapolated,pc,pf,pw,basis,edge,delta])
        distributions.append(density)
    names = [level+"_"+key for level in ("coarse","fine","extrapolated")
             for key in ("energy","gap","mean","variance")]
    header = ",".join(["volume",*names,"pc","pf","pw","basis","edge","error"])
    np.savetxt(out/"radial-python.csv",measures,delimiter=",",comments="",header=header)
    np.savetxt(out/"density.csv",np.column_stack([rho,*distributions]),delimiter=",",
               header="rho,B1,B4,B16,B64",comments="")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    coupled()
    spectra()
