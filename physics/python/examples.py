"""Generate finite arithmetic tests for all five local implementations.
Execute in physics/. The separate symbolic programs provide general checks.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"checks/python"))
from circuit import *

def occupation():
    # Occupation numbers are read with the first spin component most significant.
    I2=eye(2); P=diag([1,-1]); F=[[0,1],[0,0]]
    def chain(ops):
        A=[[1]]
        for B in ops:A=tensor(A,B)
        return A
    f=[chain([P]*j+[F]+[I2]*(3-j)) for j in range(4)]
    unit=eye(16)
    case("D1")
    for j,a in enumerate(f):
        for k,b in enumerate(f):
            eq(am(mm(a,b),mm(b,a)),sm(0,unit))
            eq(am(mm(a,adj(b)),mm(adj(b),a)),sm(int(j==k),unit))
    case("D2")
    numbers=[mm(adj(a),a) for a in f]
    scalar=combine([1,1,-1,-1],numbers)
    Q=dm(mm(scalar,scalar),combine([1]*4,numbers))
    eq(Q,adj(Q))
    eq([Q[i][i] for i in (0,12,10,15)],[0,2,-2,-4])
    case("D3")
    for j in range(12):
        eq(mm(eye(4),[ [j+1],[2],[3],[4] ]),[[j+1],[2],[3],[4]])
    case("D4")
    for a in (1,2,3):
        eq(z(1)*Q[12][12]/(2*a*a*a),z(1)/(a*a*a))
    case("D5")
    eq(dm(mm(f[0],Q),mm(Q,f[0])),sm(2,mm(f[0],dm(scalar,numbers[0]))))
    case("D6")
    volume=z(3)/2
    H=-z(2)/(3*volume)
    eq(9*H*H,2*z(1)/volume+z(1)/(volume*volume))
    eq(H+z(4)/9,0)
    case("G1")
    S=[[z(5)/4,z(3)/4],[z(3)/4,z(5)/4]]
    inv=[[z(5)/4,-z(3)/4],[-z(3)/4,z(5)/4]]
    G=[[1,2],[3,-1]];B=[[0,1],[2,0]]
    for sign in [1,-1]:
        gp=am(mm(S,G,inv),sm(sign,mm(B,inv)))
        eq(am(dm(B,mm(gp,S)),mm(S,G)),sm(1-sign,B))
    case("G2")
    beta=diag([1,1,-1,-1])
    eq(trace(mm(beta,beta)),4)
def spacetime():
    case("T1")
    i=Z(0,lit(1))
    X=[[7,1-2*i],[1+2*i,3]]
    eq(det(X),16)
    pi=[1,i];omega=scale(i,apply(X,pi))
    tw=omega+pi
    eq(dot(adj(column(tw))[0],pi+omega),0)
    eq(apply([[1,i],[-i,1]],pi),[0,0])
    case("T2");eq(det([[1,0],[z(4)/3,1]]),1)
    case("T3");eq(2+2*i*i,0)
    case("W1")
    for r in [1,2,3]:
        e=z(1)/(r*r*r)
        eq(8*(4*e*e+e*e+e*e),z(48)/(r*r*r*r*r*r))
    case("W2")
    for d,answer in [([2,-1,-1],0),([-1]*3,-3)]:
        eq(trace(diag(d)),answer)
    case("W3")
    # A repeated root has both polynomial and derivative zero.
    a=z(2);eq(a*a-4*a+4,0);eq(2*a-4,0)
    case("S1")
    for r,target in [(1,-1),(2,0),(3,z(1)/9)]:
        F=1-z(2)/r
        eq(dot([1,F/2],apply([[F,-1],[-1,0]],[1,F/2])),0)
        eq(F/r,target)
    case("S2")
    for t in [0,1,z(199)/100]:
        th=-z(2)/(2-t)
        eq(th*th/2,z(2)/((2-t)*(2-t)))
def epochs():
    case("B1")
    for u in [z(1),z(2),z(7)/2]:
        d=1+u+u*u
        p=[-u/d,(1+u)/d,u*(1+u)/d]
        eq(sum(p),1);eq(dot(p,p),1);eq(2*(p[0]-p[1]-p[2]),4*p[0]-2)
    case("B2")
    v=z(7)/2
    for switch,target in [(False,z(5)/2),(False,z(3)/2),(True,2),(False,1)]:
        v=z(1)/(v-1) if switch else v-1
        eq(v,target)
    case("B3")
    p,q,r=z(-1),-z(1)/2,z(5)/6
    eq(4*(p*q+q*r+r*p),-3)
if __name__=="__main__":
    occupation();spacetime();epochs()
    write_program();verify('build/program.txt')
