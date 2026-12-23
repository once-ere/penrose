"""AC01 to AC04. Exact rational phase arithmetic and symmetric polynomials."""
from fractions import Fraction
from math import gcd
from itertools import product

def sector(a,b):
    # One third and one sixth of a turn.
    return int(6*((Fraction(a,3)+Fraction(b,6))%1))

def order(k):
    # The three two-row determinants are 6, -3k and -4k.
    return gcd(6,3*k,4*k)

def energy(i,j,k):
    # t and p are the sum and product of squared radii.
    t,p=Fraction(i+j,8),Fraction(i*j,64)
    return int(512*(1+(t-1)**2+(k*t-2)*p))

if __name__=="__main__":
    for a,b in product(range(-6,7),repeat=2):
        r=sector(a,b)
        print("Q",a,b,r,order(r),sep=",")
    for k,i,j in product((0,4),range(17),range(17)):
        print("V",k,i,j,energy(i,j,k),sep=",")
