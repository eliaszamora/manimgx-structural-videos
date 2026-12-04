"""Córdova pp.112–127. N, mm, MPa; gross block and equivalent tension layer."""
from math import sqrt,isclose
b,h,d,dp,dt,fc,fy,Es,beta=250,600,510,65,538,20,420,200000,.85
q=.85*fc
def steel(e):return max(-fy,min(fy,Es*e))
def solve(Ap,As=2940,depth=dp):
    def calc(c):
        a=beta*c
        T=As*steel(.003*(d/c-1))
        S=-Ap*steel(.003*(depth/c-1))
        C=q*b*a
        return T,C,S,a
    lo,hi=1e-6,h
    for _ in range(90):
        c=(lo+hi)/2;T,C,S,a=calc(c)
        if T>C+S:lo=c
        else:hi=c
    c=(lo+hi)/2;T,C,S,a=calc(c)
    et=.003*(dt/c-1);phi=max(.65,min(.9,.23+.25*dt/c))
    M=(C*(d-a/2)+S*(d-depth))/1e6
    assert abs(T-C-S)<1e-5
    assert isclose((T*d-C*a/2-S*depth)/1e6,M,abs_tol=1e-8)
    return dict(Ap=Ap,As=As,c=c,a=a,T=T,C=C,S=S,fs=steel(.003*(d/c-1)),fp=steel(.003*(depth/c-1)),et=et,phi=phi,M=M,design=M*phi,depth=depth)
def verify():
    p=solve(980);v=solve(1470)
    assert isclose(p['a'],1960*420/4250)
    assert p['fs']==420 and p['fp']==-420
    assert v['fs']==420 and -420<v['fp']<0
    assert abs(4250*v['a']**2-352800*v['a']-48730500)<1e-4
    assert isclose(p['design'],429.2038308955882)
    assert isclose(v['design'],486.6588983038213)
    assert p['et']>.004 and p['et']<.005 and v['et']>.005
    assert solve(0,3500)['fs']<420 and solve(1470,3500)['fs']==420
    for As in (1000,1400,2940,4200):
        for Ap in (0,490,980,1470):
            solve(Ap,As)
    print('PASS equilibrium, moments, independent closed-form roots and yield checks')
if __name__=='__main__':verify()
