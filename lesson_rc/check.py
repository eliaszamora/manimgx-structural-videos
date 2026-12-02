"""Independent numerical integration of displaced concrete, plus closed-form benchmark."""
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi,sqrt
from model import *
def ref(c):
    a=.85*c
    N=-21.25*300*a
    M=21.25*300*a*(500-a/2)
    for y,r in BARS:
        f=max(-420,min(420,200000*.003*(y/c-1)))
        A=pi*r*r
        N+=A*f; M-=A*f*(500-y)
        upper=min(r,a-y)
        if upper>-r:
            w=lambda z:2*sqrt(max(0,r*r-z*z))
            N+=21.25*quad(w,-r,upper)[0]
            M-=21.25*quad(lambda z:w(z)*(500-y-z),-r,upper)[0]
    return N,M
for c in [40,60,65,70,75,80,90,120,187.5,200,300,550]:
    n,m=state(c);nr,mr=ref(c)
    assert abs(n-nr)<.02 and abs(m-mr)<10,(c,n,nr,m,mr)
c=brentq(lambda x:ref(x)[0],1,550)
assert abs(solve()-c)<1e-6
print('Independent quadrature and Brent pass:',c,ref(c))
