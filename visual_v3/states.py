"""Single source of truth for bisection visual state, equations, and lesson fragments."""
import json
from pathlib import Path
from engineering import response,bisect

def residual_label(value, signed=True):
    """Normalize rounded negative zero, never alter the underlying force."""
    rounded=round(value,2)
    if rounded==0:return '0.00'
    return format(rounded,'+.2f' if signed else '.2f')

def beat(c,lo,hi,phase,n,iteration=0):
    p=response(c)
    assert lo<=c<=hi
    assert response(lo).R>=0>=response(hi).R
    if phase=='midpoint':
        assert abs(c-(lo+hi)/2)<1e-8
        eq=[fr"c_m=\frac{{{lo:g}+{hi:g}}}{{2}}={c:g}\ \mathrm{{mm}}",
            fr"R(c_m)={residual_label(p.R/1000)}\ \mathrm{{kN}}"]
    elif phase=='update':
        eq=[fr"R(c_m)={residual_label(p.R/1000)}\ \mathrm{{kN}}",
            fr"[c_L,c_R]=[{lo:g},{hi:g}]\ \mathrm{{mm}}"]
    elif phase=='root':
        eq=[fr"c\approx{c:.3f}\ \mathrm{{mm}}",fr"R(c)\approx {residual_label(p.R/1000,False)}\ \mathrm{{kN}}"]
    else:
        eq=[fr"c={c:g}\ \mathrm{{mm}}",fr"R(c)={residual_label(p.R/1000)}\ \mathrm{{kN}}"]
    return dict(c=c,lo=lo,hi=hi,phase=phase,iteration=iteration,n=n,eq=eq)

def bisection_beats():
    history=bisect(n=14)
    beats=[beat(75,75,180,'endpoint','Primero evaluamos el extremo izquierdo. La tracción supera la compresión: el residual es positivo.'),
           beat(180,75,180,'endpoint','Evaluamos el extremo derecho. Ahora la compresión supera la tracción. Los residuos tienen signos opuestos, por lo que la raíz queda encerrada.')]
    for i,(lo,hi,c,r) in enumerate(history[:3],1):
        side='izquierdo' if r>0 else 'derecho'
        sign='positivo' if r>0 else 'negativo'
        beats.append(beat(c,lo,hi,'midpoint',f'Iteración {i}. Calculamos el punto medio del intervalo y evaluamos las fuerzas. El residual es {sign}.',i))
        newlo,newhi=(c,hi) if r>0 else (lo,c)
        message=(f'Reemplazamos el extremo {side} por el punto medio: ambos residuos tienen el mismo signo. El intervalo se reduce a la mitad.' if i==1 else f'Residual {sign}. Actualizamos el extremo {side} y reducimos el intervalo.')
        beats.append(beat(c,newlo,newhi,'update',message,i))
    lo,hi,c,r=history[-1]
    lo,hi=(c,hi) if r>0 else (lo,c)
    # Distinguish converged bracket from the independently evaluated root.
    from model import solve
    root=solve()
    beats.append(beat(root,lo,hi,'root','Después de las iteraciones restantes, el intervalo encierra la raíz. Con más precisión calculamos el eje neutro. El residual es prácticamente cero y las fuerzas se equilibran.',14))
    return beats

def load_story():
    story=json.loads((Path(__file__).parent/'pilot_story.json').read_text())
    for ch in story:
        if ch.get('generated')=='bisection_v5':
            ch['beats']=bisection_beats()
    return story

def verify_states():
    assert all(residual_label(v)=='0.00' for v in (-.0049,0,.0049))
    assert residual_label(-.006)=='-0.01' and residual_label(.006)=='+0.01'
    bs=bisection_beats()
    assert len(bs)==9
    for b in bs:
        p=response(b['c'])
        assert abs(p.R-(p.T-p.Cc-p.Cs))<1e-7
        assert b['lo']<=b['c']<=b['hi']
        assert response(b['lo']).R>=0>=response(b['hi']).R
    for a,b in zip(bs,bs[1:]):
        assert b['lo']>=a['lo'] and b['hi']<=a['hi']
        if b['phase']=='update':
            assert a['phase']=='midpoint' and a['c']==b['c']
            assert abs((b['hi']-b['lo'])*2-(a['hi']-a['lo']))<1e-9
    assert abs(response(bs[-1]['c']).R)<1e-6
    p=response(bs[-1]['c'])
    assert abs(p.T-p.Cc-p.Cs)<1e-6
    assert abs(p.M-(p.Cc*p.zc+p.Cs*p.zs))<1e-5
    assert round(p.Cc*p.zc/1e6,2)==291.74
    assert round(p.Cs*p.zs/1e6,2)==76.99
    assert round(p.M/1e6,2)==368.73
    print('PASS VQ-008/010: bracket, midpoint, residual, state sequence and equivalent couples')
if __name__=='__main__':verify_states()
