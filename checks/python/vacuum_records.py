"""VD14. Validate retained numerical evidence independently before publication."""
import csv
import hashlib
import math
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[2]
base = root/"physics/vacuum"
data = base/"results"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def records(name):
    with (data/(name+".csv")).open() as handle:
        return list(csv.DictReader(handle))


def verify_vacuum():
    # Check the precise sources, plots and data used in the documents.
    paths = set()
    for line in (base/"evidence.sha256").read_text().splitlines():
        digest, filename = line.split("  ")
        paths.add(filename)
        require(hashlib.sha256((root/filename).read_bytes()).hexdigest()==digest, filename)
    require(all(str(p.relative_to(root)) in paths for p in data.glob("*") if p.is_file()),
            "unregistered vacuum output")
    ref = (data/"minima-python.csv").read_bytes()
    for lang in ("rust","c","javascript","wolfram"):
        require(ref==(data/f"minima-{lang}.csv").read_bytes(),lang+" minima changed")
    count = Counter()
    iterator = iter(ref.decode().splitlines())
    for a,b,k in [(1,1,0)]+[(2,3,k) for k in range(-2,3)]:
        for p in range(-3,4):
            for q in range(-3,4):
                row = list(map(int,next(iterator).split(",")))
                require(row[:5]==[a,b,k,p,q],"wrong case")
                x,y,d,r,t = row[5:]
                first,second = a*x+k*y-p*d,b*y+k*x-q*d
                require(d==a*b*(a*b-k*k) and min(x,y,first,second)>=0
                        and x*first+y*second==0,"minimum certificate")
                require(r==(x>0)+(y>0) and t==(3 if x else 1)*(2 if y else 1),"charge test")
                count[t]+=1
    require(next(iterator,None) is None and count=={1:96,2:68,3:70,6:60},"phase counts")
    rows = records("precision")
    expected = ["isolated","damped","seed","opposite","origin","onlyPhi","onlySigma","exact"]
    require([row["case"] for row in rows]==expected,"case list")
    total = 0
    for row,rust in zip(rows,records("cvode"),strict=True):
        name = row["case"]
        samples = records(name)
        total += len(samples)
        require(len(samples)==int(rust["samples"])==1+40*int(row["end"]) and
                rust["case"]==name and 0<=float(rust["maximum"])<4.93e-6,"CVODE discrepancy")
        require(0<=float(row["balance"])<8e-10 and 0<=float(row["refinement"])<3.38e-5,"IDA")
        start = float(samples[0]["energy"])
        for j,sample in enumerate(samples):
            t,x,y,u,w,dx,dy,du,dw,lost,energy = map(float,sample.values())
            potential = ((x*x-1)**2+(y*y-1)**2)/4
            e = potential+((1.5*x*u)**2+(y*(u+w))**2+dx*dx+dy*dy+du*du+dw*dw)/2
            require(t==j/40 and abs(e-energy)<1e-13 and abs(e+lost-start)<8e-10,name)
    require(total==13688,"total samples")
    basis = records("radial-wolfram")
    require(len(basis)==8,"basis data missing")
    for i,(vol,row) in enumerate(zip([1,4,16,64],records("radial-python"),strict=True)):
        ref = basis[2*i+1]
        require(float(row["volume"])==vol==int(ref["volume"]),"wrong volume")
        for key in ("energy","gap","mean","variance"):
            require(abs(float(row["extrapolated_"+key])-float(ref[key]))<2.8e-6,key)
        require(0<float(row["pf"])<1 and float(row["edge"])<8e-10,"quantum refinement")
    density = records("density")
    for column in ("B1","B4","B16","B64"):
        require(len(density)==1024 and math.isclose(sum(float(d[column]) for d in density),64),
                "density normalization")
    print("VD01 through VD14 verified, 294 minima, 13688 matched samples, 4 volumes")


if __name__=="__main__":
    verify_vacuum()
