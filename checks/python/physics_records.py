"""Validation of retained computation records for the manuscript build."""
from pathlib import Path
from fractions import Fraction
import csv
import json

root=Path(__file__).resolve().parents[2]
base=root/'physics/results'

def require(truth,message):
    if not truth:
        raise ValueError(message)

def text(name):
    return (base/name).read_text()

def verify_physics():
    # Restrict identifiers before comparing, so duplicate or omitted names fail.
    spin='D1 D2 D3 D4 G1 G2 D5 D6'.split()
    geometry='T1 T2 W1 W2 S1 T3 W3'.split()
    dynamics='B1 B2 B3 S2'.split()
    expected=sorted(spin+geometry+dynamics)
    for name,keys in [('dark',spin),('geometry',geometry),('cosmology',dynamics)]:
        output=text(name+'.txt')
        require(all(k in output.split() for k in keys),name+' missing result')
        if name!='cosmology':
            require(sorted(text(name+'-wolfram.txt').splitlines())==
                    sorted(k+' PASS' for k in keys), name+' Wolfram outcomes')
    rows=[s.split() for s in text('coverage.tsv').splitlines()]
    require(sorted(row[0] for row in rows)==expected,'physics identifiers')
    require([int(row[1]) for row in rows]==list(range(1,20)),'test sequence')
    require(sum(int(row[2]) for row in rows)==8809,'comparison count')
    reference=''.join(k+' '+n+'\n' for _,k,n in rows)
    for name in ['python','rust','c','javascript','mathematica']:
        require((base/('witness-'+name+'.txt')).read_bytes()==reference.encode(),name)
    # Independent comparison of the exact rational orbit and solver diagnostics.
    pars=list(map(Fraction,text('parameters.txt').splitlines()))
    require(len(pars)==32 and pars==[Fraction(row['u']) for row in
            csv.DictReader(text("epochs.csv").splitlines())],'epoch mismatch')
    meta=json.loads(text('refinement.json'))
    require(meta['solver']=='IDA' and meta['goals']==[9,11],'integration method')
    require(all(0<=v<bound for v,bound in zip(meta['errors'],
        [5.54e-9,4.32e-7,2.13e-7,7e-4],strict=True)), 'published error bound')
    require(len(text('focus.csv').splitlines())==400 and
            len(text('volume.csv').splitlines())==802, 'integration samples')
    print("Verified 19 physics groups, 8809 comparisons per language and solver records")

if __name__=='__main__':
    verify_physics()
