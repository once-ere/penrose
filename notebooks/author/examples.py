"""Inputs, predictions and executable native rustSolveIt example functions.

Each tuple supplies independent test cases for a scalar expression. Use the
posim --machine interface before publishing any of the teaching text.
"""
import csv
import json
import math
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]
HERE=ROOT/"notebooks"
engines=("macos","ubuntu","windows")
examples={}

def register(key,signature,expression,*cases):
    name,params=signature.split("(")
    params=params.rstrip(")").split(",")
    assert len(cases)>=4 and all(len(row)==len(params)+1 for row in cases)
    examples[key]={"name":name,"params":params,"body":expression,"cases":cases}

# 01 to 09. The conventions, evidence and reconstructed M31 mathematics.
register("01-evidence","difference(observed,expected)","observed-expected",
         (5,5,0),(5,4,1),(103,104,-1),(104,104,0),(22013,22013,0))
register("02-events","interval(timevalue,east,north,up)","timevalue*timevalue-east*east-north*north-up*up",
         (5,3,0,0,16),(5,3,4,0,0),(5,3,4,1,-1),(0,0,0,0,0),(10,6,8,0,0))
register("03-quaternions","productnorm(a,b,c,d)","((a*c-b*d)*(a*c-b*d))+((a*d+b*c)*(a*d+b*c))",
         (1,2,3,4,125),(3,4,0,1,25),(0,1,0,1,1),(2,0,3,0,36),(1,1,1,-1,4))
register("04-octonions","associator(a,b,c)","(a*b)*c-(-1)*a*(b*c)",
         (1,1,1,2),(-1,1,1,-2),(0,1,1,0),(1,2,3,12),(2,-3,4,-48))
register("05-division","quotient(realpart,imaginarypart)","realpart/((realpart*realpart)+(imaginarypart*imaginarypart))",
         (3,4,3/25),(2,0,.5),(0,1,0),(-3,4,-3/25),(1,1,.5))
register("06-rotations","projection(angle)","cos(angle/2)",
         (0,1),(math.pi,0),(2*math.pi,-1),(3*math.pi,0),(4*math.pi,1))
register("07-boosts","boosttime(timevalue,space,speed)","(timevalue-speed*space)/sqrt(1-speed*speed)",
         (5,3,0,5),(5,3,.6,4),(5,3,-.6,8.5),(1,1,.6,.5),(1,1,-.6,2))
register("08-spinors","shell(energyvalue,momentumvalue,massvalue)","(energyvalue*energyvalue)-(momentumvalue*momentumvalue)-(massvalue*massvalue)",
         (5,4,3,0),(-5,4,3,0),(4,4,0,0),(4,4,3,-9),(3,0,3,0))
register("09-bosons","oscillator(level,cutoff)","1-cutoff*(level==cutoff-1)",
         (0,4,1),(1,4,1),(2,4,1),(3,4,-3),(4,5,-4))
# Finite fermion projection, gravity, incidence, curvature and collapse.
register("10-dark-spinor","contact(first,second,third,fourth,scalevalue)",
         "(((first+second-third-fourth)*(first+second-third-fourth))-first-second-third-fourth)/(2*(scalevalue*scalevalue*scalevalue))",
         (1,1,0,0,1,1),(1,0,1,0,1,-1),(1,1,1,1,1,-2),(1,1,0,0,2,.125),(0,0,0,0,1,0))
register("11-connection","remainder(change,signvalue)","change-signvalue*change",
         (3,1,0),(3,-1,6),(-2,1,0),(-2,-1,-4),(0,-1,0))
register("12-collapse","outward(remaining,radiusvalue)",
         "2*(-(1+remaining)/(3*(remaining+(remaining*remaining)/2))+1/radiusvalue)",
         (1,1,10/9),(1,2.25,0),(1,3,-2/9),(2,3,1/6),(.5,3,-14/15))
register("13-twistors","incidence(timevalue,depth)","-(timevalue+depth)*(timevalue-depth)",
         (1,1,0),(1,-1,0),(2,1,-3),(1,2,3),(5,3,-16))
register("14-curvature","tidal(massvalue,radiusvalue)","48*(massvalue*massvalue)/((radiusvalue*radiusvalue*radiusvalue*radiusvalue*radiusvalue*radiusvalue))",
         (1,1,48),(1,2,.75),(1,4,48/4096),(2,2,3),(0,2,0))
register("15-trapping","expansion(massvalue,radiusvalue)","(1-2*massvalue/radiusvalue)/radiusvalue",
         (1,1,-1),(1,2,0),(1,3,1/9),(0,2,.5),(2,3,-1/9))
register("16-focusing","focus(affine)","-2/(2-affine)",
         (0,-1),(1,-2),(1.5,-4),(1.9,-20),(1.99,-200))
register("17-kasner","exponent(parameter)","-parameter/(1+parameter+(parameter*parameter))",
         (1,-1/3),(2,-2/7),(3,-3/13),(4,-4/21),(10,-10/111))
register("18-volume","volumevalue(first,second,third)","exp(first+second+third)",
         (0,0,0,1),(-1,0,1,1),(-1,-1,-1,math.exp(-3)),(1,-2,-2,math.exp(-3)),
         (-.7948856651191225,-5.906056667180359,-2.598655405622944,.0000914610153773562))
# Gauge weights are only those of the proposed internal group.
register("19-gauge","exponentvalue(first,second,power)","(2*first+second)*power",
         (1,-1,1,1),(-1,1,1,-1),(3,0,1,6),(2,2,1,6),(2,-2,3,6),(1,-1,6,6))
register("20-exchange","kernelvalue(massvalue,radiusvalue)","exp(-massvalue*radiusvalue)/(4*pi*radiusvalue)",
         (0,1,1/(4*math.pi)),(1,1,math.exp(-1)/(4*math.pi)),(2,1,math.exp(-2)/(4*math.pi)),
         (1,2,math.exp(-2)/(8*math.pi)),(2,2,math.exp(-4)/(8*math.pi)))
register("21-link","constraint(flux,weight,occupation)","flux-weight*(occupation-1)",
         (0,1,1,0),(1,1,2,0),(-1,-1,2,0),(1,-1,2,2),(-1,1,0,0))
register("22-minimum","potential(first,second)","((((first*first)-1)*((first*first)-1))+(((second*second)-1)*((second*second)-1)))/4",
         (0,0,.5),(1,0,.25),(1,1,0),(-1,1,0),(.5,.5,9/32),(2,1,2.25))
register("23-selection","slope(coupling,drive,active)","coupling*active-drive",
         (0,1,1,-1),(1,1,1,0),(2,1,1,1),(-1,1,1,-2),(2,2,1,0))
register("24-dynamics","energyvalue(first,second,fieldone,fieldtwo)",
         "((((first*first)-1)*((first*first)-1))+(((second*second)-1)*((second*second)-1)))/4+(((1.5*first*fieldone)*(1.5*first*fieldone))+((fieldone+fieldtwo)*second)*((fieldone+fieldtwo)*second))/2",
         (.25,1/3,.2,-.125,.42038242669753084),(-1.5,.5,-.25,.25,.689453125),
         (0,0,0,0,.5),(1,0,0,0,.25),(1,1,0,0,0),(1,1,0,1,.5))
register("25-quantum","bound(size)","(99+67/size)/(4*size)",
         (1,41.5),(4,115.75/16),(16,103.1875/64),(64,100.046875/256),(1024,(99+67/1024)/4096))
register("26-spectrum","deviation(average,variance)","variance+((average-1)*(average-1))",
         (1,0,0),(.5,.25,.5),(1.5,.25,.5),(.9887588188628437,.021974606742339187,.0221009708957),
         (1,.01,.01))
register("27-audit","balance(initial,current,lost)","current+lost-initial",
         (.5,.25,.25,0),(.5,.25,.24,-.01),(.5,.25,.26,.01),(.5,.5,0,0),(.5,0,.5,0))

def number(x):
    """Parentheses around negative literals make exponent precedence explicit."""
    return f"({x})" if x<0 else str(x)

def commands(example):
    yield "def "+example["name"]+"("+",".join(example["params"])+") { "+example["body"]+" }"
    for case in example["cases"]:
        yield example["name"]+"("+",".join(map(number,case[:-1]))+")"

def machine(platform,lines):
    path=ROOT/"build/solveit-sources"/platform/"target/debug/posim"
    batch="".join(json.dumps({"op":"exec","code":line})+"\n" for line in lines)
    p=subprocess.run([str(path),"--machine"],input=batch+'{"op":"quit"}\n',text=True,
                     capture_output=True,timeout=45,check=True)
    results=[json.loads(row) for row in p.stdout.splitlines()]
    for line,result in zip(lines,results):
        if not result["ok"]:
            raise ValueError((platform,line,result))
    return results[:len(lines)]

if __name__=="__main__":
    reports=[]
    for platform in engines:
        lines=[line for ex in examples.values() for line in commands(ex)]
        result=iter(machine(platform,lines))
        for key,ex in examples.items():
            next(result)
            for j,case in enumerate(ex["cases"],1):
                v=next(result)["result"]
                if not math.isclose(case[-1],v,rel_tol=2e-10,abs_tol=2e-10):
                    raise ValueError((platform,key,case,v))
                reports.append([platform,key,j,case[-1],v])
    with (HERE/"results/examples.csv").open("w",newline="") as handle:
        writer=csv.writer(handle,lineterminator="\n")
        writer.writerow(["source","lesson","case","expected","observed"])
        writer.writerows(reports)
    print("N02",len(examples),"functions",len(reports),"checked evaluations")
