"""Run from checks/. Assertions stop at the first counterexample.
Each record stores the number of scalar comparisons, and the semantic test.
"""
from algebra import *
import json, pathlib
from collections import Counter
from functools import lru_cache
records={}
def begin(code,description):
    global current
    current=code
    if code in records: raise ValueError(code)
    records[code]=dict(description=description,comparisons=0)
def eq(x,y):
    if isinstance(x,s.MatrixBase):
        if x.shape!=y.shape: raise ValueError((current,x.shape,y.shape))
        x,y=list(x),list(y)
    if isinstance(x,(tuple,list)):
        for a,b in zip(x,y,strict=True): eq(a,b)
        return
    if x!=y and s.cancel(s.expand(x-y))!=0:
        raise AssertionError((current,x,y))
    records[current]['comparisons']+=1
def truth(b):
    if not b: raise AssertionError(current)
    records[current]['comparisons']+=1
def zero(n=8): return (0,)*n
def allpairs(pairs):
    for a,b in pairs: eq(a,b)
def finish(group):
    print(group,len(records),flush=True)
def basis_check():
    # A dense complex point, a real unit and two distinct rational boosts.
    a=(1,2,-3,4); b=(2,-4,1,3)
    begin('C-Q01','Two-sided quaternion identity and imaginary squares')
    for x in q: eq(mul(x,q[0]),x);eq(mul(q[0],x),x)
    for x in q[1:]: eq(mul(x,x),scale(-1,q[0]))
    begin('C-Q02','Oriented Hamilton products and anticommutation')
    for j,k,l in cycles: eq(mul(q[j],q[k]),q[l]);eq(mul(q[k],q[j]),scale(-1,q[l]))
    begin('C-Q03','Conjugation reverses products and contracts the norm')
    for x,y in product(q+[a,b],repeat=2):
        eq(bar(mul(x,y)),mul(bar(y),bar(x)));eq(mul(x,bar(x)),scale(norm(x),q[0]))
    begin('C-Q04','Norm composition on integer inputs')
    eq(norm(mul(a,b)),norm(a)*norm(b))
    begin('C-Q05','Inverse and both divisions')
    eq(mul(a,inv(a)),q[0]);eq(mul(inv(a),a),q[0])
    eq(mul(a,mul(inv(a),b)),b);eq(mul(mul(b,inv(a)),a),b)
    begin('C-Q06','Associativity on 64 ordered triples')
    for t in product(q,repeat=3): eq(assoc(*t),zero(4))
    begin('C-Q07','Imaginary product as negative dot and cross')
    u,w=M(a[1:]),M(b[1:])
    eq(mul((0,*u),(0,*w)),(-u.dot(w),*u.cross(w)))
    begin('P-B01','Symbolic quaternion associator and norm composition')
    x,y,z=[s.symbols(h+'0:4') for h in 'xyz']
    eq(assoc(x,y,z),zero(4));eq(norm(mul(x,y)),norm(x)*norm(y))
    begin('C-Q08','Pauli map multiplicativity on basis pairs')
    for u,w in product(q,repeat=2):eq(mat(mul(u,w)),mat(u)*mat(w))
    begin('C-Q09','Unitary real rotation and double sign')
    eq(U.H*U,eye(2));eq(lor(v),lor(scale(-1,v)));eq(rot.T*rot,eye(3));eq(rot.det(),1)
    for j in range(1,4):eq(M(mul(mul(v,q[j]),bar(v))[1:]),rot[:,j-1])
    begin('C-Q10','Determinant and three conjugations')
    for u in [g,v,bc]:
        A=mat(u)
        eq(A.det(),norm(u));eq(mat(bar(u)),A.adjugate());eq(mat(dag(u)),A.H)
        eq(mat(star(u)),P[2]*A.conjugate()*P[2])
    begin('C-Q11','Nontrivial bi-quaternion zero divisors')
    u=add(q[0],scale(I,q[1]));truth(u!=zero(4));eq(mul(u,bar(u)),zero(4))
    begin('C-Q12','Unit norm, inverse and special linear determinant')
    for u in gs: eq(norm(u),1);eq(mat(u).det(),1);eq(inv(u),bar(u))
    begin('C-Q13','Inverse coefficient map in both directions')
    eq(coeff(mat(bc)),bc);A=M([[2,I],[3,5]]);eq(mat(coeff(A)),A)
    begin('P-B02','Symbolic matrix map, determinant and inverse coefficients')
    eq(mat(mul(x,y)),mat(x)*mat(y));eq(mat(x).det(),norm(x));eq(coeff(mat(x)),x)
    finish('quaternions')

def octonions():
    triples=[(1,2,3),(1,4,5),(2,4,6),(3,4,7),(1,7,6),(2,5,7),(3,6,5)]
    table={(0,i):e[i] for i in range(8)}
    begin('C-O01','All unit squares and identity products')
    for i in range(1,8):
        table[i,0]=e[i];table[i,i]=scale(-1,e[0])
        eq(mul(e[i],e[i]),table[i,i]);eq(mul(e[i],e[0]),e[i]);eq(mul(e[0],e[i]),e[i])
    begin('C-O02','Cyclic orientations and opposite signs')
    for a,b,c in triples:
        for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:
            table[i,j]=e[k];table[j,i]=scale(-1,e[k])
            eq(mul(e[i],e[j]),e[k]);eq(mul(e[j],e[i]),table[j,i])
    begin('C-O03','Seven associative four-dimensional subalgebras')
    for t in triples:
        base=[e[j] for j in (0,*t)]
        for a,b,c in product(base,repeat=3):truth(mul(a,b) in base or bar(mul(a,b)) in base or scale(-1,mul(a,b)) in base);eq(assoc(a,b,c),zero())
    begin('C-O04','Left bracketing of units 1, 2 and 4')
    eq(mul(mul(e[1],e[2]),e[4]),e[7])
    begin('C-O05','Right bracketing and associator')
    eq(mul(e[1],mul(e[2],e[4])),scale(-1,e[7]));eq(assoc(e[1],e[2],e[4]),scale(2,e[7]))
    begin('C-O06','Both alternative laws')
    for a,b in product(e+[dense],repeat=2):eq(assoc(a,a,b),zero());eq(assoc(b,a,a),zero())
    begin('C-O07','Associator alternation under adjacent transpositions')
    for a,b,c in product(e,repeat=3):
        t=assoc(a,b,c);eq(t,scale(-1,assoc(b,a,c)));eq(t,scale(-1,assoc(a,c,b)))
    begin('C-O08','All three Moufang laws on 512 ordered triples')
    for t in product(e,repeat=3):allpairs(moufang(*t))
    begin('C-O09','Nonzero associator count')
    eq(sum(assoc(*t)!=zero() for t in product(e,repeat=3)),168)
    begin('C-O10','Composition, reversal and quadratic contraction')
    for a,b in product(e+[dense,other],repeat=2):
        eq(norm(mul(a,b)),norm(a)*norm(b));eq(bar(mul(a,b)),mul(bar(b),bar(a)));eq(mul(a,bar(a)),scale(norm(a),e[0]))
    begin('C-O11','Octonion divisions')
    eq(mul(dense,mul(inv(dense),other)),other);eq(mul(mul(other,inv(dense)),dense),other)
    begin('C-O12','Jacobiator equals six associators on the basis')
    for t in product(e,repeat=3):eq(jac(*t),scale(6,assoc(*t)))
    begin('C-O13','Null complex octonion product')
    a=add(e[0],scale(I,e[4]));truth(a!=zero());eq(mul(a,bar(a)),zero())
    begin('C-O14','Split signature and closure')
    base=e[:4]+[scale(I,a) for a in e[4:]]
    eq([norm(a) for a in base],[1]*4+[-1]*4)
    for a,b in product(base,repeat=2):truth(mul(a,b) in base or scale(-1,mul(a,b)) in base)
    begin('C-O15','Derivation dimension from all Leibniz equations')
    # Each column is the Leibniz defect of a matrix unit on all basis pairs.
    cols=[]
    for i,j in product(range(8),repeat=2):
        f=lambda x:scale(x[j],e[i])
        cols.append([z for a,b in product(e,repeat=2) for z in sub(f(mul(a,b)),add(mul(f(a),b),mul(a,f(b))))])
    eq(64-M(cols).to_DM().rank(),14)
    begin('P-A02','Independent Fano table versus doubling')
    for (i,j),u in table.items():eq(mul(e[i],e[j]),u)
    x,y,z=[s.symbols(h+'0:8') for h in 'xyz']
    begin('P-B03','Symbolic alternativity, conjugation and contraction')
    eq(assoc(x,x,y),zero());eq(assoc(y,x,x),zero());eq(bar(mul(x,y)),mul(bar(y),bar(x)));eq(mul(x,bar(x)),scale(norm(x),e[0]))
    begin('P-B04','Norm composition with arbitrary coefficients')
    eq(norm(mul(x,y)),norm(x)*norm(y))
    begin('P-B05','Symbolic Moufang laws')
    allpairs(moufang(x,y,z))
    begin('P-B06','Symbolic Jacobiator')
    eq(jac(x,y,z),scale(6,assoc(x,y,z)))
    finish('octonions')

cycles=[(1,2,3),(2,3,1),(3,1,2)]
v=scale(R(1,5),(3,0,0,4));g=scale(R(1,4),(5,3*I,0,0))
h=scale(R(1,12),(13,0,5*I,0))
gs=[g,h,v,mul(g,v),mul(v,h),mul(g,h)]
U=mat(v);rot=lor(v)[1:,1:];bc=(2,1-I,2+I,3)
dense=(1,-2,3,-4,5,0,2,1);other=(3,1,2,-2,-1,2,1,-1)

def latin(T):
    n=len(T);r=list(range(n))
    return list(T[0])==r and [a[0] for a in T]==r and all(sorted(row)==r for row in list(T)+list(zip(*T)))
def failures(T):
    return sum(T[T[a][b]][c]!=T[a][T[b][c]] for a,b,c in product(range(len(T)),repeat=3))
def enumerate_loops(n):
    # Complete reduced Latin squares by adding each possible next row once.
    r=tuple(range(n))
    def visit(T):
        if len(T)==n: return Counter([failures(T)==0])
        counts=Counter()
        for row in permutations(r):
            if row[0]==len(T) and all(a!=b for prev in T for a,b in zip(prev,row)): counts.update(visit(T+[row]))
        return counts
    c=visit([r]);return sum(c.values()),c[True]
def finite_loop(items,law):
    T=[[items.index(law(a,b)) for b in items] for a in items]
    truth(latin(T));truth(failures(T)>0)
    for t in product(range(len(T)),repeat=3):allpairs(moufang(*t,m=lambda i,j:T[i][j]))
def loops():
    begin('C-L01','Order five table, associativity failures and unequal inverses')
    T=[[0,1,2,3,4],[1,0,3,4,2],[2,3,4,0,1],[3,4,1,2,0],[4,2,0,1,3]]
    truth(latin(T));eq(failures(T),51);eq(T[4][2],0);eq(T[2][3],0)
    begin('C-L02','Enumerate reduced Latin squares through order five')
    eq([enumerate_loops(n) for n in range(1,6)],[(1,1),(1,1),(1,1),(4,4),(56,6)])
    begin('C-L03','Signed octonion loop and all triples')
    finite_loop(e+[scale(-1,a) for a in e],mul)
    begin('C-L04','Chein double of the permutation group on three letters')
    def perm(a,b):return tuple(a[j] for j in b)
    def inverse(a):return tuple(a.index(j) for j in range(3))
    def chein(x,y):
        a,i=x;b,j=y
        r=inverse(b) if i else b
        return (perm(r,a) if j else perm(a,r),i^j)
    finite_loop(list(product(permutations(range(3)),range(2))),chein)
    units=e+[scale(R(1,5),scale(3,g)+scale(4,h))]
    begin('C-L05','Unit norm closure, division and inverse property')
    for x,y in product(units,repeat=2):
        eq(norm(mul(x,y)),1);eq(mul(bar(x),mul(x,y)),y);eq(mul(mul(y,x),bar(x)),y)
    begin('C-L06','Nonassociativity within the norm-one loop')
    eq(assoc(e[1],e[2],e[4]),scale(2,e[7]))
    begin('C-L07','All 2401 linearized Malcev identities and Jacobi witness')
    eq(jac(e[1],e[2],e[4]),scale(12,e[7]))
    for t in product(e[1:],repeat=4):eq(malcev(*t),zero())
    begin('C-L08','Diassociative products in each two-generator span')
    for x,y in product(units,repeat=2):
        for t in product([x,y,mul(x,y)],repeat=3):eq(assoc(*t),zero())
    finish('loops')

def classification():
    begin('P-B14','Polynomial Jacobi and Malcev ideals on all 343 and 2401 tuples')
    # An oriented unit product is signed and has a single output index.
    # Tuple (index, coefficient) stays sparse even when coefficients are polynomials.
    t,r=s.symbols('t r')
    @lru_cache(None)
    def B(i,j):
        if not i or not j or i==j:return (0,0)
        z=bracket(e[i],e[j]);k=next(k for k in range(1,8) if z[k])
        c= r if min(i,j)>=4 else (-t/2 if max(i,j)>=4 else 1)
        return k,z[k]*c
    @lru_cache(None)
    def A(i,j,k):
        terms=[]
        for x,y,z in [(i,j,k),(j,k,i),(k,i,j)]:
            p,a=B(x,y);l,b=B(p,z);terms.append((l,a*b))
        indices={l for l,c in terms if c!=0}
        truth(len(indices)<=1)
        return next(iter(indices),0),s.expand(sum(c for l,c in terms))
    jacobi={A(*args)[1] for args in product(range(1,8),repeat=3)}
    relations=set()
    for a,b,c,d in product(range(1,8),repeat=4):
        sums=Counter()
        for x,y in [(a,d),(d,a)]:
            i,u=B(y,c);j,w=A(x,b,i);sums[j]+=u*w
            i,u=A(x,b,c);j,w=B(i,y);sums[j]-=u*w
        relations.update(sums.values())
    def ideal(polys):return list(s.groebner(list(polys),t,r,domain=s.QQ))
    eq(ideal(jacobi),ideal([t*(t-1),r]))
    eq(ideal(relations),ideal([t*(t-1)*(t+2),r*(t+2)]))
    records[current]['ideals']=[[str(p) for p in ideal(S)] for S in (jacobi,relations)]

def superloop():
    begin('C-S01','Lorentz generator commutators with cyclic signs')
    for a,b,c in cycles:
        j,k,l=a-1,b-1,c-1
        eq(bracket(J[j],J[k]),J[l]);eq(bracket(J[j],K[k]),K[l]);eq(bracket(K[j],K[k]),scale(-1,J[l]))
    begin('C-S02','Real dimensions of Lorentz and charge spaces')
    real=lambda x: M([s.re(t) for t in x]+[s.im(t) for t in x])
    L=[embed(u) for u in J+K];S=e[4:]+[scale(I,x) for x in e[4:]]
    for basis,n in [(L,6),(S,8),(L+S,14)]:eq(M.hstack(*map(real,basis)).rank(),n)
    begin('C-S03','Mixed bracket and twist factor')
    W=lambda u:linear(lambda x:scale(-1,mul(x,u)),q)
    for u,b in product(J+K,q):eq(bracket(embed(u),charge(b)),charge(tuple(-2*W(u)*M(b))))
    begin('C-S04','Spinor brackets reconstruct all Lorentz directions')
    for a,b in product(q,repeat=2):eq(bracket(charge(a),charge(b)),embed(sub(mul(bar(a),b),mul(bar(b),a))))
    eq(M.hstack(*(real(bracket(a,b)) for a,b in product(S,repeat=2))).rank(),6)
    begin('C-S05','Representation law and failed rescaling')
    for a,b in product(J+K,repeat=2):eq(comm(W(a),W(b)),W(bracket(a,b)))
    truth(comm(-2*W(J[0]),-2*W(J[1]))!=-2*W(J[2]))
    begin('C-S06','Twist Jacobiator and charge triple')
    for a,b,z in product(J+K,J+K,q):eq(jac(embed(a),embed(b),charge(z)),charge(tuple(-6*W(bracket(a,b))*M(z))))
    eq(jac(*e[4:7]),scale(-12,e[7]))
    begin('C-S07','Automorphism preserves products, norm and composition')
    A=lambda x:action(g,v,x)
    for x,y in product(e+[dense],repeat=2):
        eq(A(mul(x,y)),mul(A(x),A(y)));eq(norm(A(x)),norm(x));eq(A(action(h,v,x)),action(mul(g,h),mul(v,v),x))
    begin('C-S08','Full rotation on both blocks')
    for x in e:eq(action(scale(-1,q[0]),q[0],x),x[:4]+scale(-1,x[4:]))
    begin('C-S09','Weyl columns and commuting isospin')
    psi=lambda b:-eps*mat(b).T
    for a,b in product(gs,q+[bc]):eq(psi(mul(mul(v,b),bar(a))),mat(a)*psi(b)*U.T)
    begin('C-S10','Isospin commutators, spectrum and quadratic Casimir')
    T=[I*linear(lambda x:V(a,x)) for a in J]
    for i,j,k in cycles:eq(comm(T[i-1],T[j-1]),I*T[k-1])
    truth(T[2].eigenvals()=={0:4,R(1,2):2,R(-1,2):2})
    eq(sum((a*a for a in T),zeros(8)),diag(zeros(4),R(3,4)*eye(4)))
    begin('C-S11','Lorentz and isospin derivations obey Leibniz and commute')
    for op,inputs in [(D,J+K),(V,J)]:
        for u,x,y in product(inputs,e,e):eq(op(u,mul(x,y)),add(mul(op(u,x),y),mul(x,op(u,y))))
    for u,t,x in product(J+K,J,e):eq(D(u,V(t,x)),V(t,D(u,x)))
    begin('C-S12','Loop conjugation in both associations')
    for a,b in product(gs,q):
        z=charge(mul(b,mul(a,a)))
        eq(mul(mul(embed(a),charge(b)),embed(bar(a))),z);eq(mul(embed(a),mul(charge(b),embed(bar(a)))),z)
    begin('C-S13','Parity on the quaternion subalgebra')
    parity=lambda x:mul(mul(e[4],x),bar(e[4]))
    for a in q+[bc]:eq(parity(embed(a)),embed(bar(a)))
    begin('C-S14','Left multiplication commutator obstruction')
    left=lambda a:linear(lambda b:mul(a,b))
    truth(comm(left(e[1]),left(e[4]))!=left(bracket(e[1],e[4])))
    begin('C-S15','Real span of all Jacobiators')
    # Alternation reduces the exhaustive rank computation to distinct unordered triples.
    from itertools import combinations
    eq(M.hstack(*(real(jac(*t)) for t in combinations(L+S,3))).to_DM().rank(),14)
    begin('C-S16','Rotation Casimir, third component, boost relation')
    Z=[linear(lambda x:D(u,x)) for u in J]
    eq(-sum((a*a for a in Z),zeros(8)),diag(0,2,2,2,*([R(3,4)]*4)))
    truth((I*Z[2]).eigenvals()=={0:2,1:1,-1:1,R(1,2):2,R(-1,2):2})
    for i,u in enumerate(K):eq(linear(lambda x:D(u,x)),I*Z[i])
    begin('C-S17','Parity obstruction and three doubled products')
    truth(parity(e[3])!=mul(parity(e[1]),parity(e[2])))
    for a,b in product(gs,repeat=2):
        eq(mul(embed(a),charge(b)),charge(mul(b,a)));eq(mul(charge(a),embed(b)),charge(mul(a,bar(b))))
        eq(mul(charge(a),charge(b)),embed(scale(-1,mul(bar(b),a))))
    classification();finish('super-loop')

def spacetime():
    x,y=M([5,1,2,2]),M([1,0,0,1])
    begin('C-M01','Hermitian events and trace coordinates')
    for z in [x,y,*map(M,q)]:
        X=mat(event(z));eq(X,X.H);eq(X,pauli(z));eq(M([(p*X).trace()/2 for p in P]),z)
    begin('C-M02','Three causal classes')
    for z,t in [(x,16),(y,0),(M(q[1]),-1)]:eq(norm(event(z)),t);eq(mat(event(z)).det(),t)
    begin('C-M03','Polarization with the source example')
    eq(dot(event(x),event(y)),3);eq((norm(event(x+y))-norm(event(x))-norm(event(y)))/2,3)
    begin('C-M04','Product outside the Hermitian subspace')
    z=mul(event(q[1]),event(q[2]));eq(z,scale(-1,q[3]));truth(z!=dag(z))
    begin('C-M05','Proper orthochronous boosts and rotations')
    for u in gs:
        A=lor(u);eq(A.T*eta*A,eta);eq(A.det(),1);truth(A[0,0]>=1)
    begin('C-M06','Double sign and composition')
    for a,b in product(gs,repeat=2): eq(lor(mul(a,b)),lor(a)*lor(b));eq(lor(a),lor(scale(-1,a)))
    begin('C-M07','Real infinitesimal rotation and boost matrices')
    for j,k,l in cycles:
        eq(vector(J[j-1]),generator(k,l));eq(vector(K[j-1]),generator(j,0))
    begin('C-M08','Observer frame Gram matrix')
    for a in gs:
        B=lor(star(a));eq(B.T*eta*B,eta)
    begin('C-M09','Null spinor outer product and covariance')
    w=M([1+I,2-I]);A=w*w.H;eq(A.det(),0);truth(A.trace()>0)
    for a in gs:
        r=mat(a)*w;eq(pauli(lor(a)*M(coords(coeff(A)))),r*r.H)
    begin('C-M10','Four Lorentz components')
    for F in [eta,-eta]:eq(F.T*eta*F,eta);eq(F.det(),-1)
    eq(len({(F.det(),F[0,0]) for F in [eye(4),eta,-eta,-eye(4)]}),4)
    begin('C-M11','All Lorentz and translation brackets')
    ids=range(4)
    for a,b,c,d in product(ids,repeat=4):
        eq(comm(generator(a,b),generator(c,d)),eta[b,c]*generator(a,d)-eta[a,c]*generator(b,d)-eta[b,d]*generator(a,c)+eta[a,d]*generator(b,c))
    tr=[eye(5)[:,j]*eye(5)[4,:] for j in ids]
    for a,b,c in product(ids,repeat=3):
        eq(comm(diag(generator(a,b),0),tr[c]),eta[b,c]*tr[a]-eta[a,c]*tr[b]);eq(comm(tr[a],tr[b]),zeros(5))
    begin('P-A03','Quaternion basis action versus the trace formula')
    for a in gs:eq(linear(lambda z:coords(mul(mul(a,event(z)),dag(a))),q),lor(a))
    begin('P-B07','Symbolic Minkowski determinant')
    z=M(s.symbols('z:4',real=True));eq(mat(event(z)).det(),z.dot(eta*z))
    begin('P-B16','General rotation and boost modulo unit constraints')
    # Sine and cosine half angle (or hyperbolic counterparts) are algebraic variables.
    n=M(s.symbols('n:3',real=True));a,b=s.symbols('a b',real=True)
    for f,sign in [(1,1),(I,-1)]:
        A=lor((a,*(f*b*n)))
        target=block(1,zeros(3,1),zeros(3,1),(1-2*b*b)*eye(3)+2*b*b*n*n.T+2*a*b*cross(n)) if sign==1 else block(1+2*b*b,2*a*b*n,2*a*b*n,eye(3)+2*b*b*n*n.T)
        G=s.groebner([n.dot(n)-1,a*a+sign*b*b-1],*n,a,b)
        for term in A-target:eq(G.reduce(term.expand())[1],0)
    finish('space-time')

def fermions():
    ids=range(4)
    begin('C-F01','All Clifford anticommutators and adjoints')
    for a,b in product(ids,repeat=2):
        eq(gamma[a]*gamma[b]+gamma[b]*gamma[a],2*eta[a,b]*eye(4));eq(gamma[a].H,eta[a,a]*gamma[a])
    begin('C-F02','Chirality order, square and anticommutators')
    eq(chi,diag(-1,-1,1,1));eq(chi**2,eye(4))
    for A in gamma:eq(A*chi+chi*A,zeros(4))
    begin('C-F03','Spinor covariance, adjoint and conjugate map')
    for a in gs:
        S=spin(a);eq(mat(star(a)),mat(a).H.inv());eq(S.H*gamma[0]*S,gamma[0])
        for j in ids:eq(S.inv()*gamma[j]*S,sum((lor(a)[j,i]*gamma[i] for i in ids),zeros(4)))
    begin('C-F04','Infinitesimal spin generators')
    for j,k,l in cycles:
        eq(gen(J[j-1]),comm(gamma[k],gamma[l])/4);eq(gen(K[j-1]),comm(gamma[0],gamma[j])/4)
    begin('C-F05','On-shell positive and negative energy equations')
    m=3;k=M([5,0,0,4]);X,Y,u,w=pair(k,m)
    eq((slash(k)-m*eye(4))*u,zeros(4,2));eq((slash(k)+m*eye(4))*w,zeros(4,2))
    begin('C-F06','Positive Hermitian square roots')
    eq(X*Y,m*eye(2));eq(X**2,pauli(eta*k));eq(Y**2,pauli(k));truth(X.is_positive_definite and Y.is_positive_definite)
    begin('C-F07','Normalization, orthogonality and spin sums')
    for B,t in [(u,1),(w,-1)]:
        eq(B.H*B,2*k[0]*eye(2));eq(B.H*gamma[0]*B,t*2*m*eye(2));eq(B*B.H*gamma[0],slash(k)+t*m*eye(4))
    eq(u.H*gamma[0]*w,zeros(2));eq(u.H*pair(eta*k,m)[3],zeros(2))
    begin('C-F08','Reflected equal-time spin sum')
    wp=pair(eta*k,m)[3];eq(u*u.H+wp*wp.H,2*k[0]*eye(4))
    begin('C-F09','Three Jordan-Wigner modes and number multiplicities')
    F=[tensor(*([P[3]]*i+[M([[0,1],[0,0]])]+[eye(2)]*(2-i))) for i in range(3)]
    for a,b in product(F,repeat=2):
        eq(a*b+b*a,zeros(8));eq(a*b.H+b.H*a,int(a==b)*eye(8))
    truth(sum((a.H*a for a in F),zeros(8)).eigenvals()=={0:1,1:3,2:3,3:1})
    begin('C-F10','Charge matrix transposition')
    eq(C.T,-C);eq(C**2,-eye(4))
    for A in gamma:eq(C*A*C.inv(),-A.T)
    begin('C-F11','Antilinear charge involution and intertwining')
    Z=-I*gamma[2];eq(Z*Z.conjugate(),eye(4));eq(Z,-C*gamma[0].T)
    for a in gs:eq(spin(a)*Z,Z*spin(a).conjugate())
    begin('C-F12','Antisymmetric invariant spin forms')
    for a,B in product(gs,[C,sing]):eq(B.T,-B);eq(spin(a).T*B*spin(a),B)
    begin('C-F13','Isovector pair covariance and singlet symmetry')
    for B in [C,sing]:
        H=tensor(B,eps);eq(H,H.T)
        for j in range(3):
            A=tensor(B,eps*P[j+1]);eq(A.T,-A)
            R8=tensor(eye(4),U);S8=tensor(spin(g),eye(2))
            eq(S8.T*A*S8,A);eq(R8.T*A*R8,sum((rot[j,k]*tensor(B,eps*P[k+1]) for k in range(3)),zeros(8)))
    begin('C-F14','Commuting Dirac and isospin factors')
    for a in gs:eq(comm(tensor(spin(a),eye(2)),R8),zeros(8))
    begin('C-F15','Rest spin matrix elements')
    for B in pair(M([m,0,0,0]),m)[2:]:eq(B.H*tensor(eye(2),P[3])*B/(4*m),P[3]/2)
    begin('C-F16','Parity and antiunitary time reversal matrices')
    T=gamma[1]*gamma[3]
    for a in gs:
        eq(eta*lor(a)*eta,lor(star(a)));eq(gamma[0]*spin(a)*gamma[0],spin(star(a)));eq(T*spin(a).conjugate()*T.inv(),spin(star(a)))
    begin('P-B08','Clifford contraction with arbitrary vectors')
    k=M(s.symbols('k:4',real=True));p=M(s.symbols('p:4',real=True))
    eq(slash(k)*slash(p)+slash(p)*slash(k),2*k.dot(eta*p)*eye(4))
    begin('P-B09','Symbolic square roots, equations and both completeness relations')
    m=s.Symbol('m',positive=True);E=k[0];d=2*(E+m)
    # Work with numerators, then reduce by the mass shell polynomial.
    X=pauli(eta*k)+m*eye(2);Y=pauli(k)+m*eye(2)
    u=X.col_join(Y);w=X.col_join(-Y)
    def shell(A):
        for f in A:eq(s.rem(s.expand(f),k.dot(eta*k)-m*m,E),0)
    shell(X*Y-d*m*eye(2));shell(X*X-d*pauli(eta*k));shell(Y*Y-d*pauli(k))
    for B,t in [(u,1),(w,-1)]:
        shell((slash(k)-t*m*eye(4))*B);shell(B*B.H*gamma[0]-d*(slash(k)+t*m*eye(4)))
    begin('P-B10','Symbolic equal-time spin sums')
    wp=Y.col_join(-X);shell(u*u.H+wp*wp.H-2*E*d*eye(4))
    begin('P-B15','Arbitrary Majorana choice before normalization')
    eq(w*(-eps),Z*u.conjugate())
    finish('fermions')

def bosons():
    E,p,m=s.symbols('E p m',positive=True)
    begin('C-B01','Scalar equal-time Fourier weights after momentum reflection')
    for a,b in [(1,1),(I*E,-I*E),(1,-I*E)]:
        eq((a*s.conjugate(b)-s.conjugate(a)*b)/(2*E),I if a==1 and b!=1 else 0)
    begin('C-B02','Trace of a finite commutator and truncated oscillator defect')
    for n in range(2,8):
        A=zeros(n)
        for j in range(1,n):A[j-1,j]=s.sqrt(j)
        eq(comm(A,A.H).trace(),0);eq(comm(A,A.H)-eye(n),diag(*([0]*(n-1)+[-n])))
    a,b,n=[eye(3)[:,j] for j in range(3)]
    begin('C-B03','Massive polarization metric and completeness')
    pol=polar(n,a,b,5,4,3);k=M([5,0,0,4]);V4=M.hstack(*pol)
    eq(k.T*eta*V4,zeros(1,3));eq(V4.H*eta*V4,-eye(3));eq(outer(pol),-eta+k*k.T/9)
    begin('C-B04','Lower spatial Proca variable and conjugate momentum')
    # Positive-frequency momentum coefficient i(E epsilon^j - k^j epsilon^0).
    def weight(A,E,w):return I*(E*A[1:,1:]-A[1:,0]*w.T)/(2*E)
    eq(2*weight(outer(pol),s.Integer(5),4*n),I*eye(3))
    begin('C-B05','Quarter-turn helicity phases')
    for z,t in zip(pol,[-I,1,I]):eq(diag(1,M([[0,-1,0],[1,0,0],[0,0,1]]))*z,t*z)
    begin('C-B06','Transverse projector on a non-axial direction')
    a,b,n=[lor(scale(R(1,5),(3,4,0,0)))[1:,j] for j in range(1,4)]
    eq(outer(polar(n,a,b,5,4,3)[::2])[1:,1:],eye(3)-n*n.T)
    begin('P-B11','Arbitrary orthonormal frame, massive polarization sum')
    # Verify in moving frame; transport tensor identities by a symbolic orthogonal matrix.
    a,b,n=[eye(3)[:,j] for j in range(3)];pol=polar(n,a,b,E,p,m);A=outer(pol);k=M([E,0,0,p])
    def shell(D):
        for f in D:eq(s.rem(s.cancel(f).as_numer_denom()[0],E*E-p*p-m*m,E),0)
    V4=M.hstack(*pol);shell(V4.H*eta*V4+eye(3));shell(k.T*eta*V4);shell(A+eta-k*k.T/m**2)
    R3=M(3,3,s.symbols('r:9',real=True));D=diag(1,R3)
    shell(D*A*D.T+diag(1,-R3*R3.T)-(D*k)*(D*k).T/m**2)
    begin('P-B12','General transverse rotation and helicity')
    c,t=s.symbols('c t',real=True);L=diag(1,M([[c,-t,0],[t,c,0],[0,0,1]]))
    for z,f in zip(pol,[c-I*t,1,c+I*t]):eq(L*z,f*z)
    begin('P-B13','Proca equal-time Fourier weights on the mass shell')
    shell(weight(A,E,p*n)+weight(eta*A*eta,E,-p*n)-I*eye(3))
    finish('bosons')

def verify(program):
    for task in (basis_check,octonions,loops,superloop,spacetime,fermions,bosons):task()
    expected=set(pathlib.Path(program).read_text().split())
    if set(records)!=expected or len(expected)!=104:raise ValueError(expected^set(records))
    pathlib.Path('results/exact.json').write_text(json.dumps(records,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':verify('identifiers.txt')
