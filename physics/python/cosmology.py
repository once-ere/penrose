"""Verify saved IDA output and derive exact Kasner identities. No time
integration occurs here. The discrete map is evaluated in rational arithmetic.
"""
from fractions import Fraction
from pathlib import Path
import json
import sympy as s
import numpy as np

def require(ok):
    if not ok: raise ArithmeticError('cosmology check failed')
def zero(expr):
    require(s.factor(expr)==0)
def kasner(u):
    d=1+u+u*u
    return (-u/d,(1+u)/d,u*(1+u)/d)
def transition(u):
    """End a rational sequence at u=1 instead of dividing by zero."""
    if u<1:raise ValueError('ordered parameter must be at least one')
    if u==1:return None
    if u>=2:return u-1
    return 1/(u-1)
def orbit(seed,limit):
    u=Fraction(seed)
    for j in range(limit):
        if u is None:break
        yield j,u,kasner(u)
        u=transition(u)

def verify():
    u,t,w=s.symbols("u t w",positive=True)
    p=kasner(u)
    zero(sum(p)-1);zero(sum(x*x for x in p)-1)
    zero(2*(p[0]-p[1]-p[2])-(4*p[0]-2))
    # Proper-time scale factor t^p and the coordinate light travel distance.
    for x in p:zero(s.diff(t**(1-x)/(1-x),t)*t**x-1)
    zero(2-(1+w)-(1-w))
    # The Kretschmann scalar for a diagonal power-law metric in an
    # orthonormal frame, including the spatial sectional curvatures.
    coeff=4*(sum((x*(x-1))**2 for x in p)+sum((p[j]*p[j-1])**2 for j in range(3)))
    zero(coeff+16*s.prod(p));zero(coeff.subs(u,2)-s.Rational(576,343))
    require([entry[1] for entry in orbit('7/2',10)]==[Fraction(7,2),Fraction(5,2),Fraction(3,2),2,1])
    # A reproducible rational orbit and an era change with a nonzero remainder.
    data=list(orbit("3141592653589793/1000000000000000",32))
    require(len(data)==32)
    require([u for j,u,p in data]==list(map(Fraction,Path("results/parameters.txt").read_text().splitlines())))
    Path("results/epochs.csv").write_text("epoch,u,p1,p2,p3\n"+"".join(
       ",".join(map(str,[j,u,*p]))+"\n" for j,u,p in data))
    print('B1 Kasner sums, wall exponent, null distance derivative, density exponent, curvature coefficient at u=2',coeff.subs(u,2))
    print('B2 ordered transitions including u=1 and 2, epochs',len(data))
    # Verify preservation of the Hamiltonian constraint polynomial by the
    # six first order equations with X=a^2, Y=b^2, Z=c^2.
    X,Y,Z,P,Q,R=s.symbols('X Y Z P Q R')
    constraint=4*(P*Q+Q*R+R*P)-X**2-Y**2-Z**2+2*(X*Y+Y*Z+Z*X)
    flow=[2*P*X,2*Q*Y,2*R*Z,((Y-Z)**2-X**2)/2,((Z-X)**2-Y**2)/2,((X-Y)**2-Z**2)/2]
    zero(sum(constraint.diff(x)*val for x,val in zip((X,Y,Z,P,Q,R),flow,strict=True)))
    A=np.loadtxt("results/volume.csv",delimiter=",",skiprows=1)
    require(A.shape==(801,8) and np.isfinite(A).all())
    time,a,b,c,p,q,r,volume=A.T
    require(np.allclose(A[0],[0,0,0,0,-1,-.5,5/6,1],rtol=0,atol=1e-12))
    require(np.allclose(time,np.linspace(0,16,801)) and np.all(volume>0))
    x,y,z=np.exp(2*A[:,1:4].T)
    residual=4*(p*q+q*r+r*p)-x*x-y*y-z*z+2*(x*y+y*z+z*x)
    require(abs(residual).max()<1e-6 and abs(volume-np.exp(a+b+c)).max()<1e-7)
    print("B3 volume samples, maximum constraint error, final volume",len(A),abs(residual).max(),volume[-1])
    # Focusing test against the analytic solution, on every saved point.
    lam,theta,remaining=np.loadtxt("results/focus.csv",delimiter=",",skiprows=1).T
    y=-2/(2-t);zero(y.diff(t)+y*y/2)
    require(len(lam)==399 and np.allclose(lam,np.linspace(0,1.99,399)))
    require(abs(theta*(2-lam)+2).max()<1e-5 and abs(remaining-(2-lam)).max()<1e-6)
    meta=json.loads(Path("results/refinement.json").read_text())
    require(meta["solver"]=="IDA" and np.all(np.array(meta["errors"])<[1e-6,1e-4,1e-5,1e-2]))
    print("S2 focusing samples, final expansion, residual",len(lam),theta[-1],abs(theta*(2-lam)+2).max())
if __name__=='__main__':verify()
