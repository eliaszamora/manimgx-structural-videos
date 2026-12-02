"""Flexión pura, MPa y mm. Tracción positiva. Barras concentradas en su centro."""
from math import pi, asin, sqrt
B,H,D,DP,FC,FY,ES = 300.,550.,500.,60.,25.,420.,200000.
Q,BETA = .85*FC,.85
BARS=[(D,12.5)]*4+[(DP,10.)]*2
def segment(r,u):
    if u<=-r: return 0.,0.
    if u>=r: return pi*r*r,0.
    return r*r*(asin(u/r)+pi/2)+u*sqrt(r*r-u*u),-2/3*(r*r-u*u)**1.5
def state(c,bars=BARS):
    a=BETA*c
    n=-Q*B*a
    moment=Q*B*a*(D-a/2)
    for y,r in bars:
        area=pi*r*r
        f=max(-FY,min(FY,ES*.003*(y-c)/c))
        ai,si=segment(r,a-y)
        n+=area*f+Q*ai
        moment-=area*f*(D-y)+Q*(ai*(D-y)-si)
    return n,moment
def solve(bars=BARS):
    lo,hi=1e-6,H
    assert state(lo,bars)[0]>0>state(hi,bars)[0]
    for _ in range(70):
        mid=(lo+hi)/2
        if state(mid,bars)[0]>0: lo=mid
        else: hi=mid
    return (lo+hi)/2
if __name__=='__main__':
    c=solve(); n,m=state(c)
    assert abs(n)<1e-6 and abs(c-119.896)<.01 and abs(m/1e6-368.73)<.02
    assert abs(segment(10,0)[0]-50*pi)<1e-10
    assert abs(segment(10,0)[1]+2000/3)<1e-10
    assert -.0021<.003*(DP/c-1)<0 and .003*(D/c-1)>.005
    print(c,n,m/1e6)
