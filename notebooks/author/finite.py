"""N05. Translate the finite arithmetic program into independent posim cells.

The indexed operations come from checks/python/witnesses.py via circuit.py.
Every cell reconstructs its own transitive dependencies, including registers
from other sections. Keep repeated comparisons. These are finite evaluations,
not replacements for the polynomial identities in the symbolic implementation.
"""
from examples import HERE,ROOT,machine,engines
from collections import Counter,defaultdict
from fractions import Fraction
import json

# Each reconstructed identifier appears exactly once in these eight lessons.
def topic(key):
    if key.startswith("C-"):
        return {"Q":3,"O":4,"L":5,"S":6,"M":7,"F":8,"B":9}[key[2]]
    if key.startswith("P-A"):
        return {"P-A02":4,"P-A03":3}[key]
    return (3,3,4,4,4,4,2,8,8,8,9,9,9,5,8,7)[int(key[3:])-1]

def program():
    table=(ROOT/"checks/results/coverage.tsv").read_text().splitlines()
    rows=[tuple(map(int,line.split())) for line in (HERE/"results/finite.txt").read_text().splitlines()]
    registers=[Fraction(0)]
    byid=defaultdict(list)
    for index,(op,a,b,k) in enumerate(rows,1):
        v=Fraction(0)
        if op==0:
            v=Fraction(a)
        else:
            x,y=registers[a],registers[b]
            if op==1: v=x+y
            elif op==2: v=x-y
            elif op==3: v=x*y
            elif op==4: v=x/y
            elif op in (5,6):
                assert (x==y)==(op==5)
                byid[k].append((op,a,b))
            else: raise ValueError(op)
        registers.append(v)
    assert len(table)==len(byid)==104
    # Exact rational evaluation above is independent of the simulator's floats.
    for line in table:
        key,number,count=line.split()
        tests=byid[int(number)]
        assert len(tests)==int(count)
        known={0}
        code=["let r0 = 0"]
        def ensure(i):
            if i in known:return
            op,a,b,_=rows[i-1]
            assert op<5
            if not op:
                expr=str(a)
            else:
                ensure(a)
                ensure(b)
                expr=f"r{a} {' +-*/'[op]} r{b}"
            code.append(f"let r{i} = {expr}")
            known.add(i)
        for op,a,b in tests:
            ensure(a)
            ensure(b)
        counts=Counter(tests)
        # Count equivalent tests of the same pair by integer multiplicity.
        # Never remove a comparison solely because both inputs have the same ID.
        code.append("let passed = 0")
        for (op,a,b),copies in counts.items():
            relation="<" if op==5 else ">="
            code.append(f"let passed = passed + {copies}*(abs(r{a}-r{b}) {relation} 0.00000001)")
        fn="finite"+number
        body="def "+fn+"() {\n  "+"\n  ".join(code)+"\n  passed\n}"
        yield key,topic(key),body,fn+"()",int(count),len(counts)

if __name__=="__main__":
    tests=list(program())
    out={}
    for platform in engines:
        answers=machine(platform,[q for _,_,body,call,_,_ in tests for q in (body,call)])
        for j,(key,lesson,body,call,n,pairs) in enumerate(tests):
            actual=answers[2*j+1]["result"]
            if n!=actual:raise ValueError((key,actual,n))
            out.setdefault(key,dict(lesson=lesson,distinct=pairs,count=n))[platform]=actual
    (HERE/"results/finite.json").write_text(json.dumps(out,indent=2)+"\n")
    print("N05",len(out),"identifiers",sum(r["count"] for r in out.values()),"comparisons per engine")
