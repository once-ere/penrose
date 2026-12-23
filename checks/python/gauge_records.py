"""Fail publication on missing, stale, inconsistent or malformed dark gauge data."""
from pathlib import Path
from itertools import product
from math import gcd,isclose,isfinite
import csv

root=Path(__file__).resolve().parents[2]
data=root/"physics/gauge/results"

def require(ok,condition):
    if not ok:raise ValueError(condition)

def verify_gauge():
    """Use only the standard library, so the publication gate needs no kernel."""
    def lines(name):return (data/name).read_text().splitlines()
    expected=[f'DG{i:02d}' for i in range(1,14)]
    require([l.split()[0] for l in lines('gauge.txt')]==expected[:8]+['DG13'],'gauge results')
    require(lines('gauge-wolfram.txt')+lines('extension-wolfram.txt')==
            [k+' PASS' for k in expected[:8]+expected[-2:]],'symbolic tests')
    first=lines("link.txt")
    require(first==lines("link-wolfram.txt") and len(first)==3,'independent link matrices')
    require(first[0].endswith("physical 28 wrong-sign violations 0 768 0 768") and
            first[1].startswith("DG10 physical traces 8 256 464 6528 "),'Gauss law or moments')
    values=list(map(int,first[2].split()[4:]))
    # Multiply the factors, keeping coefficients in descending order.
    poly=[1]
    for factor in [[1,0]]*14+[[1,0,-20]]*4+[[1,-4,-16,8]]*2:
        new=[0]*(len(poly)+len(factor)-1)
        for i,u in enumerate(poly):
            for j,v in enumerate(factor):new[i+j]+=u*v
        poly=new
    require(poly==values,'energy polynomial')
    ref=(data/'characters-python.csv').read_bytes()
    for lang in ('c','rust','javascript','wolfram'):
        require(ref==(data/f'characters-{lang}.csv').read_bytes(),lang)
    args=product(range(-3,4),range(-3,4),range(6),range(6))
    for row,(a,b,j,k) in zip(ref.splitlines(),args,strict=True):
        r=(2*a+b)%6
        target=[a,b,j,k,r,(-r)%6,6//gcd(6,r),(a*j+b*k)%6,3*j%6,2*(j+k)%6,
                int((j-2*k)%6==0),a*a+b*b,4*(a-b)**2+9*b*b,36]
        require(list(map(int,row.split(b',')))==target,'character row')
    def numbers(name):
        with (data/name).open() as src:
            table=csv.reader(src);next(table)
            return [list(map(float,row)) for row in table]
    x,y=numbers('exchange.csv'),numbers('exchange-wolfram.csv')
    require(len(x)==len(y)==161,'radial samples')
    for l,r in zip(x,y,strict=True):
        require(len(l)==5 and all(isfinite(a) and a>0 and isclose(a,b,rel_tol=6e-12)
                for a,b in zip(l,r,strict=True)),'radial potential or force')
    spectrum=numbers('levels.csv')
    require([n for e,n in spectrum]==[4,2,14,2,4,2],'level multiplicities')
    for j,moment in enumerate((28,8,256,464,6528)):
        require(isclose(sum(n*e**j for e,n in spectrum),moment,abs_tol=2e-6),'spectral moment')
    print("DG01 through DG13 verified with 1764 character rows and 161 radial samples")

if __name__=='__main__':verify_gauge()
