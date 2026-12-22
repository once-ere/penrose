"""Compile independent finite test cases to a shared arithmetic program.
No answers from reconstruct.py are input. Registers start at 1, register 0 is zero.
The five evaluators implement literals, addition, subtraction, multiplication,
division, equality and inequality, in that order. The last column is the test number.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product,permutations
from pathlib import Path

rows=[]; names=[]; current=0
def case(name):
    global current
    if name in names:raise ValueError(name)
    names.append(name);current=len(names)
def emit(op,a,b):
    rows.append((op,a,b,current));return len(rows)
@lru_cache(None)
def lit(n): return emit(0,n,0) if n else 0
@lru_cache(None)
def calc(op,a,b):
    # Eliminate literal zeros only. Do not evaluate a comparison at compile time.
    if op==3 and (not a or not b):return 0
    if op==3 and a==lit(1):return b
    if op==3 and b==lit(1):return a
    if op in (1,2) and not b:return a
    if op==1 and not a:return b
    return emit(op,a,b)
def plus(a,b):return calc(1,a,b)
def minus(a,b):return calc(2,a,b)
def times(a,b):return calc(3,a,b)
class Z:
    """A complex scalar is a pair of references to real registers."""
    def __init__(self,r,i=0):self.r,self.i=r,i
    def conj(self):return Z(self.r,minus(0,self.i))
    def __add__(self,b):
        b=z(b);return Z(plus(self.r,b.r),plus(self.i,b.i))
    __radd__=__add__
    def __neg__(self):return Z(minus(0,self.r),minus(0,self.i))
    def __sub__(self,b):return self+-z(b)
    def __rsub__(self,b):return z(b)+-self
    def __mul__(self,b):
        b=z(b);return Z(minus(times(self.r,b.r),times(self.i,b.i)),plus(times(self.r,b.i),times(self.i,b.r)))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=z(b)
        if b.i:raise ValueError('division requires a real denominator')
        return Z(calc(4,self.r,b.r),calc(4,self.i,b.r) if self.i else 0)
def z(a):return a if isinstance(a,Z) else Z(lit(a))
def eq(a,b):
    if isinstance(a,(list,tuple)):
        for x,y in zip(a,b,strict=True):eq(x,y)
    else:
        a,b=z(a),z(b);emit(5,a.r,b.r)
        if a.i or b.i:emit(5,a.i,b.i)
def ne(a,b):emit(6,z(a).r,z(b).r)
def scale(c,x):return [c*a for a in x]
def add(x,y):return [a+b for a,b in zip(x,y,strict=True)]
def sub(x,y):return add(x,scale(-1,y))
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def mat(n,m,f):return [[f(i,j) for j in range(m)] for i in range(n)]
def eye(n):return mat(n,n,lambda i,j:int(i==j))
def diag(v):return mat(len(v),len(v),lambda i,j:v[i] if i==j else 0)
def transpose(A):return list(map(list,zip(*A,strict=True)))
def adj(A):return [[z(x).conj() for x in r] for r in transpose(A)]
def mm(A,*args):
    for B in args:A=[[dot(r,c) for c in transpose(B)] for r in A]
    return A
def tensor(A,B):return [[a*b for a in x for b in y] for x in A for y in B]
def sm(c,A):return [scale(c,r) for r in A]
def am(A,B):return [add(a,b) for a,b in zip(A,B,strict=True)]
def dm(A,B):return am(A,sm(-1,B))
def com(A,B):return dm(mm(A,B),mm(B,A))
def trace(A):return sum(A[i][i] for i in range(len(A)))
def combine(x,L):
    A=sm(0,L[0])
    for a,B in zip(x,L,strict=True):A=am(A,sm(a,B))
    return A
def det(A):
    if len(A)==1:return A[0][0]
    return sum((-1)**j*a*det([r[:j]+r[j+1:] for r in A[1:]]) for j,a in enumerate(A[0]))
def column(x):return [[a] for a in x]
def apply(A,x):return transpose(mm(A,column(x)))[0]
def outer(x):return mm(column(x),adj(column(x)))
def write_program():
    if not all(any(o>=5 and k==i for o,a,b,k in rows) for i in range(1,len(names)+1)):raise ValueError('untested case')
    Path('build').mkdir(exist_ok=True)
    Path('build/program.txt').write_text(''.join('%d %d %d %d\n'%r for r in rows))
    Path('build/order.txt').write_text('\n'.join(names)+'\n')

def verify(program):
    """Rational interpreter; discrepancies are fatal, including a zero divisor."""
    regs=[Fraction(0)];counts={}
    for line in Path(program).read_text().splitlines():
        op,a,b,k=map(int,line.split())
        if op==0:r=Fraction(a)
        else:
            x,y=regs[a],regs[b]
            if op==1:r=x+y
            elif op==2:r=x-y
            elif op==3:r=x*y
            elif op==4:r=x/y
            elif op in (5,6):
                if (x==y)!=(op==5):raise ArithmeticError((names[k-1],len(regs),x,y))
                counts[k]=counts.get(k,0)+1;r=Fraction(0)
            else:raise ValueError(op)
        regs.append(r)
    for k in sorted(counts):print(k,counts[k])
