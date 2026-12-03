"""Symbolic lesson's engineering reference. N, mm, MPa; not a production design engine."""
from math import pi,sqrt,isclose

def beta1(fc):
    assert fc>0
    return max(.65,min(.85,.85-.05*(fc-28)/7))

def steel(e,fy,Es):
    return max(-fy,min(fy,Es*e))

def design(b,d,dp,fc,fy,Es,Mu,et=.005,intercepted=True):
    assert 0<dp<d and et>=.005 and Mu>0
    c=.003*d/(.003+et);a=beta1(fc)*c;q=.85*fc
    fs=steel(et,fy,Es);fp=steel(.003*(dp/c-1),fy,Es)
    C=q*b*a;M1=C*(d-a/2);Mreq=Mu/.9
    if Mreq<=M1:return dict(branch='single_possible',M1=M1,c=c,a=a)
    assert dp<c
    # Point-layer representation for the fully inside or fully outside cases.
    assert (dp<a)==intercepted
    net=-fp-(q if intercepted else 0)
    assert net>0 and fs>0
    M2=Mreq-M1;Cs=M2/(d-dp);Asp=Cs/net;As=(C+Cs)/fs
    return dict(branch='double',c=c,a=a,fs=fs,fp=fp,C=C,Cs=Cs,As=As,Asp=Asp,M1=M1,M2=M2,M=Mreq)

def check_case(b,d,dp,fc,fy,Es,Mu,inside):
    p=design(b,d,dp,fc,fy,Es,Mu,intercepted=inside)
    assert p['branch']=='double'
    # Independently reconstruct forces and sum moments about top face.
    c=p['c'];a=p['a'];q=.85*fc
    es=.003*(d-c)/c;ep=.003*(dp-c)/c
    F=p['As']*steel(es,fy,Es)
    Np=p['Asp']*steel(ep,fy,Es)+(q*p['Asp'] if inside else 0)
    Nc=-q*b*a
    assert abs(F+Np+Nc)<1e-6
    assert isclose(F*d+Np*dp+Nc*a/2,Mu/.9,rel_tol=1e-12)
    assert isclose(p['M1']+p['M2'],Mu/.9)
    return p

def verify():
    # Internal regression cases only; not numeric examples in the lesson.
    p=check_case(300,500,60,25,420,200000,450e6,True)
    assert isclose(p['fp'],-408) and 428<p['Asp']<430
    assert 2813<p['As']<2815
    p=check_case(300,500,35,25,420,200000,450e6,True)
    assert p['fp']==-420
    p=check_case(300,500,170,25,420,200000,450e6,False)
    assert p['fp']<0
    assert design(300,500,60,25,420,200000,200e6)['branch']=='single_possible'
    assert beta1(25)==.85 and beta1(70)==.65
    print('PASS symbolic design: nonyielding, yielding, outside block, single branch and independent signed moments')
if __name__=='__main__':verify()
