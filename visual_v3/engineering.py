"""Pure engineering layer, independent of ManimGX. Units: N, mm, MPa."""
from dataclasses import dataclass
from math import pi
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'lesson_rc'))
import model as rc

@dataclass(frozen=True)
class SectionSpec:
    b: float=300.
    h: float=550.
    d: float=500.
    dp: float=60.
    fc: float=25.
    fy: float=420.
    Es: float=200000.
    n: int=4
    diameter: float=25.
    np: int=2
    diameter_p: float=20.
    beta: float=.85
    ecu: float=.003
    @property
    def As(self):return self.n*pi*self.diameter**2/4
    @property
    def Asp(self):return self.np*pi*self.diameter_p**2/4
    @property
    def q(self):return .85*self.fc

S=SectionSpec()

@dataclass(frozen=True)
class Response:
    c: float
    a: float
    es: float
    esp: float
    fs: float
    fsp: float
    T: float
    Cc: float
    Cs: float
    R: float
    M: float
    zc: float
    zs: float

def response(c,s=S):
    """Positive T, Cc and Cs are magnitudes in the pilot range (75–200 mm).
    Cs is net of displaced concrete; partial correction moment uses first moment.
    Outside this range top steel may be in tension, lower steel may be intercepted.
    """
    if not 75<=c<=200:raise ValueError('pilot domain is 75–200 mm')
    a=s.beta*c
    es=s.ecu*(s.d/c-1);esp=s.ecu*(s.dp/c-1)
    fs=max(-s.fy,min(s.fy,s.Es*es));fsp=max(-s.fy,min(s.fy,s.Es*esp))
    ai,si=rc.segment(s.diameter_p/2,a-s.dp)
    if a>=s.d-s.diameter/2:raise ValueError('lower layer intersects block')
    T=s.As*fs;Cc=s.q*s.b*a
    Cs=-s.Asp*fsp-s.q*s.np*ai
    zc=s.d-a/2;zs=s.d-s.dp
    M=Cc*zc+Cs*zs+s.q*s.np*si
    # Moment correction: subtract q*((d-y)*Ai-Si), therefore +q*Si.
    return Response(c,a,es,esp,fs,fsp,T,Cc,Cs,T-Cc-Cs,M,zc,zs)

def bisect(lo=75.,hi=180.,n=14):
    assert response(lo).R>0>response(hi).R
    history=[]
    for _ in range(n):
        mid=(lo+hi)/2; r=response(mid).R
        history.append((lo,hi,mid,r))
        if r>0:lo=mid
        else:hi=mid
    return history

def phi(et):
    """ACI 318-08, nonspiral section, permitted Grade 420 threshold 0.002."""
    return max(.65,min(.9,.65+.25*(et-.002)/.003))

def verify():
    for c in range(75,201):
        p=response(c); r,m=rc.state(c)
        assert abs(p.R-r)<1e-6,(c,p.R,r)
        assert abs(p.M-m)<1e-5,(c,p.M,m)
    p=response(rc.solve())
    assert abs(p.R)<1e-6 and abs(p.M/1e6-368.7298)<1e-4
    assert abs(p.T/1000-824.668)<.001
    assert abs(p.Cs/1000-174.981)<.001
    assert abs(p.Cc/1000-649.687)<.001
    assert abs(phi(.004)-.8166666667)<1e-9
    assert phi(.002)==.65 and phi(.005)==.9
    assert abs(bisect()[-1][2]-p.c)<.01
    print('PASS: 126 states cross-checked with original model; example, bisection, phi')
if __name__=='__main__':verify()
