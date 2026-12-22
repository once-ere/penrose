"""Independent finite witnesses. Use the oriented Fano lines rather than doubling.
The exact reference suite performs the polynomial proofs. These checks exercise
a second construction, including nonzero witnesses for failure statements.
"""
from circuit import *
I=Z(0,lit(1));half=z(1)/2
E=eye(8);Q=eye(4);id2=eye(2);id4=eye(4)
sig=[id2,[[0,1],[1,0]],[[0,-I],[I,0]],diag([1,-1])]
eps=sm(I,sig[2]);metric=diag([1,-1,-1,-1])
cycle=[(1,2,3),(2,3,1),(3,1,2)]
tab={(i,i):(-1,0) for i in range(1,8)}
for i in range(8):tab[0,i]=tab[i,0]=(1,i)
for a,b,c in [(1,2,3),(1,4,5),(2,4,6),(3,4,7),(1,7,6),(2,5,7),(3,6,5)]:
    for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:tab[i,j]=(1,k);tab[j,i]=(-1,k)
def mul(x,y):
    u=[0]*len(x)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            sign,k=tab[i,j]
            if k<len(u):u[k]=u[k]+sign*a*b
    return u
def bar(x):return [x[0]]+scale(-1,x[1:])
def cc(x):return [z(a).conj() for a in x]
def norm(x):return dot(x,x)
def br(a,b):return sub(mul(a,b),mul(b,a))
def assoc(a,b,c):return sub(mul(mul(a,b),c),mul(a,mul(b,c)))
def jac(a,b,c,f=br):return add(add(f(f(a,b),c),f(f(b,c),a)),f(f(c,a),b))
def laws(x,y,t,m=mul):
    eq(m(x,m(y,m(x,t))),m(m(m(x,y),x),t))
    eq(m(m(m(t,x),y),x),m(t,m(x,m(y,x))))
    eq(m(m(x,y),m(t,x)),m(m(x,m(y,t)),x))
def pauli(x):return combine(x,sig)
def matq(x):return pauli([x[0]]+scale(-I,x[1:]))
def luc(x):return [trace(mm(p,x))*half for p in sig]
def lor(u):return transpose([luc(mm(matq(u),p,adj(matq(u)))) for p in sig])
def spin(u):
    A,B=matq(cc(u)),matq(u)
    return mat(4,4,lambda i,j:(A if i<2 else B)[i%2][j%2] if i//2==j//2 else 0)
def embed(x):return x+[0]*4
def charge(x):return [0]*4+x
def act(u,v,x):return mul(mul(u,x[:4]),bar(u))+mul(mul(v,x[4:]),bar(u))
def left(f):return transpose([f(a) for a in E])
def D(u):return left(lambda x:br(u,x[:4])+scale(-1,mul(x[4:],u)))
def V(u):return left(lambda x:charge(mul(u,x[4:])))
def check_derivation(A,x,y):eq(apply(A,mul(x,y)),add(mul(apply(A,x),y),mul(x,apply(A,y))))
v=scale(z(1)/5,[3,4,0,0]);g=scale(z(1)/4,[5,0,3*I,0]);U=matq(v)
R=[r[1:] for r in lor(v)[1:]]
X=list(map(z,[2,3,-1,4]));Y=list(map(z,[-1,3,2,1]));Zq=list(map(z,[3,1,0,2]))
A=X+Y;B=Y+Zq;F=Zq+X
def algebra():
    case('C-Q01');eq(mul(X,Q[0]),X);eq(mul(Q[0],X),X)
    case('C-Q02')
    for i,j,k in cycle:eq(mul(Q[i],Q[j]),Q[k]);eq(mul(Q[j],Q[i]),scale(-1,Q[k]))
    case('C-Q03');eq(bar(mul(X,Y)),mul(bar(Y),bar(X)));eq(mul(X,bar(X)),scale(norm(X),Q[0]))
    case('C-Q04');eq(norm(mul(X,Y)),norm(X)*norm(Y))
    case('C-Q05');eq(mul(X,mul(bar(X),Y)),scale(norm(X),Y));eq(mul(mul(Y,bar(X)),X),scale(norm(X),Y))
    case('C-Q06')
    for t in product(Q,repeat=3):eq(assoc(*t),[0]*4)
    case('C-Q07');eq(mul([0]+X[1:],[0]+Y[1:]),[-11,-9,9,9])
    case('C-Q08');eq(matq(mul(X,Y)),mm(matq(X),matq(Y)))
    case('C-Q09');eq(mm(U,adj(U)),id2);eq(det(R),1);eq(mm(R,transpose(R)),eye(3))
    case('C-Q10');b=add(X,scale(I,Y));eq(det(matq(b)),norm(b));eq(matq(bar(cc(b))),adj(matq(b)))
    case('C-Q11');x=add(Q[0],scale(I,Q[1]));eq(mul(x,bar(x)),[0]*4)
    case('C-Q12');eq(det(matq(g)),1);eq(mul(g,bar(g)),Q[0])
    case('C-Q13');c=luc(matq(b));eq([c[0]]+scale(I,c[1:]),b)
    case('P-B01');eq(assoc(X,Y,Zq),[0]*4)
    case('P-B02');eq(matq(mul(b,cc(b))),mm(matq(b),matq(cc(b))))
    case('C-O01')
    for x in E[1:]:eq(mul(x,x),scale(-1,E[0]))
    case('C-O02')
    for x,y in permutations(E[1:],2):eq(mul(x,y),scale(-1,mul(y,x)))
    case('C-O03')
    for x,y in permutations(E[1:],2):eq(assoc(x,y,mul(x,y)),[0]*8)
    case('C-O04');eq(mul(mul(E[1],E[2]),E[4]),E[7])
    case('C-O05');eq(mul(E[1],mul(E[2],E[4])),scale(-1,E[7]))
    case('C-O06');eq(assoc(A,A,B),[0]*8);eq(assoc(A,B,B),[0]*8)
    case('C-O07');eq(assoc(A,B,F),scale(-1,assoc(B,A,F)))
    case('C-O08');laws(A,B,F)
    case('C-O09')
    # For basis elements each squared associator has value 0 or 4.
    eq(sum(z(norm(assoc(*t))) for t in product(E,repeat=3)),4*168)
    case('C-O10');eq(norm(mul(A,F)),norm(A)*norm(F))
    case('C-O11');eq(mul(bar(F),mul(F,A)),scale(norm(F),A))
    case('C-O12');eq(jac(A,B,F),scale(6,assoc(A,B,F)))
    case('C-O13');x=add(E[0],scale(I,E[4]));eq(mul(x,bar(x)),[0]*8)
    case('C-O14');eq([norm(x) for x in E[:4]+[scale(I,x) for x in E[4:]]],[1]*4+[-1]*4)
    case('C-O15')
    # Inner derivations [La,Lb]+[La,Rb]+[Ra,Rb]. Verify their 14-dimensional span
    # by fraction-free row elimination independent of the Leibniz nullspace.
    basis=[]
    for x,y in permutations(E[1:],2):
        if x.index(1)>y.index(1):continue
        f=lambda u:sub(br(br(x,y),u),scale(3,assoc(x,y,u)))
        H=left(f);check_derivation(H,A,B)
        w=sum(H,[])
        for j,u in basis:w=sub(scale(u[j],w),scale(w[j],u))
        if any(w):
            import math
            l=math.gcd(*w);w=[a//l for a in w];basis.append((next(i for i,a in enumerate(w) if a),w))
    eq(len(basis),14)
    case('P-A02');eq(mul(A,B),sub(mul(X,Y),mul(bar(Zq),Y))+add(mul(Zq,X),mul(Y,bar(Y))))
    a,b,c=[add(u,scale(I,w)) for u,w in [(A,F),(B,A),(F,B)]]
    case('P-B03');eq(assoc(a,b,b),[0]*8);eq(mul(c,bar(c)),scale(norm(c),E[0]))
    case('P-B04');eq(norm(mul(a,b)),norm(a)*norm(b))
    case('P-B05');laws(a,b,c)
    case('P-B06');eq(jac(a,b,c),scale(6,assoc(a,b,c)))

def loops():
    case('C-L01')
    T=['01234','10342','23401','34120','42013']
    m=lambda i,j:int(T[i][j])
    eq(sum(z(int(m(m(a,b),c)!=m(a,m(b,c)))) for a,b,c in product(range(5),repeat=3)),51)
    case('C-L02')
    # Independent cell-by-cell enumeration with column masks.
    for n,want in enumerate([(1,1),(1,1),(1,1),(4,4),(56,6)],1):
        square=[list(range(n))]+[[j]+[-1]*(n-1) for j in range(1,n)]
        def visit():
            for i,j in product(range(1,n),repeat=2):
                if square[i][j]<0:
                    for a in set(range(n))-set(square[i])-{r[j] for r in square}:
                        square[i][j]=a;yield from visit();square[i][j]=-1
                    return
            yield int(all(square[square[i][j]][k]==square[i][square[j][k]] for i,j,k in product(range(n),repeat=3)))
        results=list(visit());eq(len(results),want[0]);eq(sum(map(z,results)),want[1])
    case('C-L03');laws(E[1],scale(-1,E[2]),E[4]);ne(assoc(E[1],E[2],E[4])[7],0)
    case('C-L04')
    # S3 as the dihedral group of a triangle; the third bit labels the doubling.
    def chein(x,y):
        a,b,i=x;c,d,j=y
        if i:c=-(-1)**d*c
        return ((c+(-1)**d*a if j else a+(-1)**b*c)%3,b^d,i^j)
    elements=list(product(range(3),range(2),range(2)))
    for t in product(elements,repeat=3):laws(*t,m=chein)
    u=scale(z(1)/5,scale(3,v)+scale(4,g))
    case('C-L05');eq(norm(u),1);eq(mul(bar(u),mul(u,A)),A)
    case('C-L06');eq(assoc(E[1],E[2],E[4]),scale(2,E[7]))
    case('C-L07');eq(jac(A,B,br(A,F)),br(jac(A,B,F),A));eq(jac(E[1],E[2],E[4]),scale(12,E[7]))
    case('C-L08');eq(assoc(u,A,mul(u,A)),[0]*8)
def charges():
    case('C-S01');eq(br(scale(I,Q[1]),scale(I,Q[2])),scale(-2,Q[3]))
    case('C-S02');eq(det([r[1:] for r in (E[1:4]+E[4:])]),1)
    case('C-S03');eq(br(embed(Q[2]),charge(X)),charge(scale(2,mul(X,Q[2]))))
    case('C-S04');eq(br(charge(X),charge(Y)),embed(sub(mul(bar(X),Y),mul(bar(Y),X))))
    case('C-S05')
    W=lambda u:transpose([scale(-1,mul(b,u)) for b in Q])
    eq(com(W(Q[1]),W(Q[2])),W(br(Q[1],Q[2])))
    case('C-S06');eq(jac(E[4],E[5],E[6]),scale(-12,E[7]))
    case('C-S07');eq(act(g,v,mul(A,B)),mul(act(g,v,A),act(g,v,B)))
    case('C-S08');eq(act(scale(-1,Q[0]),Q[0],A),X+scale(-1,Y))
    case('C-S09')
    psi=lambda b:mm(sm(-1,eps),transpose(matq(b)))
    eq(psi(act(g,v,A)[4:]),mm(matq(g),psi(Y),transpose(U)))
    case('C-S10');Ts=[sm(I*half,V(x)) for x in Q[1:]]
    eq(com(*Ts[:2]),sm(I,Ts[2]))
    case('C-S11');check_derivation(D(Q[2]),A,B);check_derivation(V(Q[3]),A,B);eq(com(D(Q[2]),V(Q[3])),sm(0,E))
    case('C-S12');eq(mul(mul(embed(g),charge(Y)),embed(bar(g))),charge(mul(Y,mul(g,g))))
    parity=lambda a:mul(mul(E[4],a),bar(E[4]))
    case('C-S13');eq(parity(embed(X)),embed(bar(X)))
    case('C-S14')
    L=lambda x:left(lambda y:mul(x,y))
    witness=dm(com(L(E[1]),L(E[4])),L(br(E[1],E[4])))
    ne(witness[7][2],0)
    case('C-S15')
    # Each of the seven axes is attained; multiplication by i supplies the other seven.
    for j in range(1,8):
        t=next(t for t in permutations(E[1:],3) if jac(*t)[j]==12)
        eq(jac(*t),scale(12,E[j]));eq(jac(scale(I,t[0]),*t[1:]),scale(12*I,E[j]))
    case('C-S16');Mats=[D(x) for x in Q[1:]]
    eq(combine([-half*half]*3,[mm(d,d) for d in Mats]),diag([0,2,2,2]+[3*half*half]*4))
    case('C-S17');ne(parity(E[3])[3],mul(parity(E[1]),parity(E[2]))[3])
    case('P-B14')
    # Independent finite parameter grid for the symbolic classification.
    for t,r in product(range(-3,4),range(3)):
        def bracket(x,y):
            u,b=x[:4],x[4:];w,c=y[:4],y[4:]
            return add(br(u,w),scale(r,sub(mul(bar(b),c),mul(bar(c),b))))+scale(t,sub(mul(b,w),mul(c,u)))
        f=lambda a,b,c:jac(a,b,c,bracket)
        x,y,w=[add(u,[0]*8) for u in [A,B,F]]
        x[0]=y[0]=w[0]=0
        delta=sub(f(x,y,bracket(x,w)),bracket(f(x,y,w),x))
        if t==-2 or (t in (0,1) and r==0):eq(delta,[0]*8)
        else:ne(dot(delta,delta),0)

def geometry():
    x=[z(5),z(1),z(2),z(2)];A=lor(g)
    case('C-M01');eq(luc(pauli(x)),x);eq(pauli(x),adj(pauli(x)))
    case('C-M02');eq(det(pauli(x)),16);eq(det(pauli([1,0,1,0])),0)
    case('C-M03');eq(dot(x,apply(metric,[1,0,0,1])),3)
    case('C-M04');eq(mm(sig[1],sig[2]),sm(I,sig[3]))
    case('C-M05');eq(mm(transpose(A),metric,A),metric);eq(det(A),1)
    case('C-M06');eq(lor(mul(g,v)),mm(A,lor(v)));eq(lor(scale(-1,g)),A)
    case('C-M07')
    for j,k,l in cycle:
        for u,a,b in [(scale(half,Q[j]),k,l),(scale(I*half,Q[j]),j,0)]:
            G=matq(u);H=transpose([luc(am(mm(G,p),mm(p,adj(G)))) for p in sig])
            eq(H,mat(4,4,lambda r,c:int(r==a)*metric[b][c]-int(r==b)*metric[a][c]))
    case('C-M08');B=lor(cc(g));eq(mm(transpose(B),metric,B),metric)
    case('C-M09');w=[I,1-I];eq(det(outer(w)),0);eq(luc(outer(apply(matq(g),w))),apply(A,luc(outer(w))))
    case('C-M10');eq(det(metric),-1);eq(mm(metric,A,metric),B)
    case('C-M11')
    P=[mat(5,5,lambda a,b:int(a==i and b==4)) for i in range(4)]
    for i,j,k in product(range(4),repeat=3):
        G=mat(5,5,lambda a,b: int(a==i)*metric[j][b]-int(a==j)*metric[i][b] if b<4 else 0)
        eq(com(G,P[k]),dm(sm(metric[j][k],P[i]),sm(metric[i][k],P[j])))
    case('P-A03');eq(pauli(apply(A,x)),mm(matq(g),pauli(x),adj(matq(g))))
    case('P-B07');eq(det(pauli(x)),dot(x,apply(metric,x)))
    case('P-B16');eq(A,[[17*half*half*half,0,15*half*half*half,0],[0,1,0,0],[15*half*half*half,0,17*half*half*half,0],[0,0,0,1]])
    eq(R,[[1,0,0],[0,z(-7)/25,z(-24)/25],[0,z(24)/25,z(-7)/25]])

def fields():
    G=[tensor(sig[1],id2)]+[tensor(eps,p) for p in sig[1:]]
    C=sm(I,mm(G[2],G[0]));ch=sm(I,mm(*G));S=spin(g);Z4=sm(0,id4)
    case('C-F01')
    for i,j in product(range(4),repeat=2):eq(am(mm(G[i],G[j]),mm(G[j],G[i])),sm(2*metric[i][j],id4))
    case('C-F02');eq(ch,diag([-1,-1,1,1]))
    case('C-F03')
    for j in range(4):eq(mm(G[j],S),mm(S,combine(lor(g)[j],G)))
    case('C-F04')
    for j,k,l in cycle:eq(sm(half*half,com(G[k],G[l])),tensor(id2,sm(-I*half,sig[j])))
    # E=5, m=3, spatial momentum along the second axis. The denominator is four.
    k=[z(5),0,4,0];p=apply(metric,k);slash=combine(p,G)
    a=sm(half*half,am(pauli(p),sm(3,id2)));b=sm(half*half,am(pauli(k),sm(3,id2)))
    u=a+b;w=a+sm(-1,b);wp=b+sm(-1,a)
    case('C-F05');eq(mm(slash,u),sm(3,u));eq(mm(slash,w),sm(-3,w))
    case('C-F06');eq(mm(a,a),pauli(p));eq(mm(b,b),pauli(k));eq(mm(a,b),sm(3,id2))
    case('C-F07');eq(mm(adj(w),G[0],w),sm(-6,id2));eq(mm(adj(u),G[0],u),sm(6,id2))
    case('C-F08');eq(am(mm(u,adj(u)),mm(wp,adj(wp))),sm(10,id4))
    case('C-F09')
    annih=[[0,z(1)],[0,0]]
    modes=[tensor(tensor(annih,id2),id2),tensor(tensor(sig[3],annih),id2),tensor(tensor(sig[3],sig[3]),annih)]
    for i,j in product(range(3),repeat=2):
        f,h=modes[i],adj(modes[j]);eq(am(mm(f,h),mm(h,f)),sm(int(i==j),eye(8)))
    case('C-F10');eq(transpose(C),sm(-1,C))
    for A in G:eq(mm(C,A),sm(-1,mm(transpose(A),C)))
    case('C-F11');Zc=sm(-I,G[2]);eq(mm(Zc,transpose(adj(S))),mm(S,Zc))
    case('C-F12');sing=mm(C,ch)
    for Y in [C,sing]:eq(mm(transpose(S),Y,S),Y)
    case('C-F13')
    for H in [C,sing]:
        eq(tensor(H,eps),transpose(tensor(H,eps)))
        T=tensor(id4,U);pairs=[tensor(H,mm(eps,p)) for p in sig[1:]]
        for j,M in enumerate(pairs):
            eq(transpose(M),sm(-1,M));eq(mm(transpose(T),M,T),combine(R[j],pairs))
    case('C-F14');eq(com(tensor(S,id2),T),sm(0,eye(8)))
    case('C-F15')
    for sign in [1,-1]:
        rest=id2+sm(sign,id2);eq(mm(adj(rest),tensor(id2,sig[3]),rest),sm(2,sig[3]))
    case('C-F16');eq(mm(G[0],S,G[0]),spin(cc(g)))
    case('P-B08');eq(mm(slash,slash),sm(9,id4))
    case('P-B09')
    for r,t in [(u,3),(w,-3)]:eq(mm(r,adj(r),G[0]),am(slash,sm(t,id4)))
    case('P-B10');eq(am(slash,combine(k,G)),sm(10,G[0]))
    case('P-B15');eq(mm(w,sm(-1,eps)),mm(Zc,transpose(adj(u))))
    case('C-B01');eq((5*I+5*I)/10,I)
    case('C-B02')
    O=[[0,z(1),0],[0,0,z(2)],[0,0,0]]
    eq(trace(com(O,adj(O))),0);ne(trace(eye(3)),trace(com(O,adj(O))))
    for tag,r in [('C',eye(3)),('P',R)]:
        a,b,n=transpose(r)
        # Circular vectors have norm squared two until the outer product is divided by two.
        t=[0]+add(a,scale(I,b));w=cc(t);long=[z(4)/3]+scale(z(5)/3,n);k=[z(5)]+scale(4,n)
        proj=sm(half,am(outer(t),outer(w)));total=am(proj,outer(long))
        case(tag+('-B03' if tag=='C' else '-B11'));eq(total,dm(sm(z(1)/9,outer(k)),metric))
        case(tag+('-B04' if tag=='C' else '-B13'))
        eq(mat(3,3,lambda i,j:total[i+1][j+1]-total[i+1][0]*k[j+1]/5),eye(3))
        case(tag+('-B05' if tag=='C' else '-B12'))
        turn=am(outer(n),dm(mm(column(b),[a]),mm(column(a),[b])))
        eq(apply(turn,t[1:]),scale(-I,t[1:]));eq(apply(turn,w[1:]),scale(I,w[1:]))
        if tag=='C':
            case('C-B06');eq([row[1:] for row in proj[1:]],dm(eye(3),outer(n)))
if __name__=='__main__':
    algebra();loops();charges();geometry();fields()
    expected=Path('identifiers.txt').read_text().split()
    if sorted(names)!=expected: raise AssertionError(set(names)^set(expected))
    write_program();verify('build/program.txt')
