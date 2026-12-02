"""Engineering graphics from a shared state; all depths use the same vertical datum."""
from engineering import S,response,phi,bisect
from layout import *
from math import pi

def force_arrow(x,y,end,color):
    # Exact proportional length, with a bounded triangular tip even for short forces.
    length=abs(end-x); sign=1 if end>x else -1
    tip=min(.14,length*.36); half=min(.075,tip*.65)
    return group(line(x,y,end-sign*tip,y,color,4),polygon([(end,y),(end-sign*tip,y+half),(end-sign*tip,y-half)],color,1.0))

def dimension(x,y1,y2,label,side=1):
    return group(line(x,y1,x,y2,MUT),line(x-.09,y1,x+.09,y1,MUT),line(x-.09,y2,x+.09,y2,MUT),
                 math(label,x+side*.38,(y1+y2)/2,39 if label=='a' else 34,MUT))

def section_diagram(p,x=0,top=1.4,h=2.8,block=True,dimensions=False):
    Y=lambda d:top-h*d/S.h
    w=h*S.b/S.h
    items=[m.Rectangle(width=w,height=h,stroke_color=MUT,stroke_width=2,fill_color=GRID,fill_opacity=.25).move_to([x,top-h/2,0])]
    if block:
        bh=h*p.a/S.h
        items.append(m.Rectangle(width=w,height=bh,stroke_color=RED,fill_color=RED,fill_opacity=.23,stroke_width=1.3).move_to([x,top-bh/2,0]))
    for dx in (-.36,-.12,.12,.36):
        items.append(dot(x+dx*w,Y(S.d),BLUE,h*S.diameter/(2*S.h)))
    for dx in (-.28,.28):
        items.append(dot(x+dx*w,Y(S.dp),RED if p.esp<0 else BLUE,h*S.diameter_p/(2*S.h)))
    items.append(line(x-w/2-.12,Y(p.c),x+w/2+.12,Y(p.c),GOLD,2))
    if dimensions:
        items.extend([dimension(x-w/2-.35,top,Y(p.c),'c',-1),dimension(x+w/2+.32,top,Y(S.d),'d')])
    return group(*items)

def strain_diagram(p,x=0,top=1.4,h=2.8,scale=80.):
    Y=lambda d:top-h*d/S.h
    X=lambda d:x+scale*S.ecu*(d/p.c-1)
    items=[line(x,top+.10,x,top-h-.10,MUT,2),
           polygon([(X(0),top),(x,top),(x,Y(p.c))],RED,.28),
           polygon([(x,Y(p.c)),(x,Y(S.h)),(X(S.h),Y(S.h))],BLUE,.22),
           line(X(0),top,X(S.h),Y(S.h),WHITE,3),
           line(x,Y(S.dp),X(S.dp),Y(S.dp),RED,3),
           dot(X(S.dp),Y(S.dp),RED,.045),dot(X(S.d),Y(S.d),BLUE,.045),
           line(x,Y(S.d),X(S.d),Y(S.d),BLUE,3),
           math(r'-0.003',x-.34,top+.34,32,RED),
           math(r'\varepsilon_s',X(S.d)+.30,Y(S.d)+.20,34,BLUE)]
    return group(*items)

def whitney_diagram(p,x=0,top=1.4,h=2.8,width=.85):
    ya=top-h*p.a/S.h
    return group(line(x,top,x,top-h-.10,MUT,2),
                 polygon([(x,top),(x-width,top),(x-width,ya),(x,ya)],RED,.32),
                 math(r'-0.85f_c^\prime',x-width/2-.20,top+.48,31,RED),
                 dimension(x+.23,top,ya,'a'))

def force_diagram(p,x=0,top=1.4,h=2.8,scale=.0000011,arms=False):
    """Right cut face; diagram valid for fully intercepted compression bars only.
    Keep near-coincident physical elevations; move labels via leaders, not arrows.
    """
    assert p.a>=S.dp+S.diameter_p/2
    Y=lambda d:top-h*d/S.h
    yc=Y(p.a/2); ys=Y(S.dp); yt=Y(S.d)
    items=[line(x,top+.12,x,top-h-.12,MUT,2),
        force_arrow(x-.20,yc,x-.20-scale*p.Cc,RED),
        force_arrow(x+.70,ys,x+.70-scale*p.Cs,GOLD),
        force_arrow(x,yt,x+scale*p.T,BLUE),
        line(x-.20-scale*p.Cc,yc,x-1.16,yc+.30,RED,1.5),
        math(r'C_c',x-1.16,yc+.62,34,RED),
        line(x+.70-scale*p.Cs,ys,x+.64,ys-.40,GOLD,1.5),
        math(r"C'_s",x+.64,ys-.78,34,GOLD),
        math('T',x+scale*p.T/2,yt-.34,34,BLUE)]
    if arms:
        items.extend([dimension(x+1.44,yc,yt,'z_c'),dimension(x+2.06,ys,yt,'z_s')])
    return group(*items)

def compatibility(p):
    top=1.30; h=2.95
    items=[section_diagram(p,-1.62,top,h,False,True),
           strain_diagram(p,.75,top,h,85),
           line(-2.65,top-h*p.c/S.h,2.13,top-h*p.c/S.h,GOLD,1.5),
           dot(.75,top-h*p.c/S.h,GOLD,.065),
           text('Sección',-1.62,1.97,27,MUT),text('Deformaciones',.80,2.15,27,MUT),
           math(r"\varepsilon(0)=-0.003",-.0,-2.02,30,RED)]
    return group(*items)

def related(p,arms=False):
    top=1.02; h=2.80
    xs=(-5.25,-2.58,.45,3.60)
    items=[section_diagram(p,xs[0],top,h,True,False),
           strain_diagram(p,xs[1],top,h,85),
           whitney_diagram(p,xs[2],top,h,.85),
           force_diagram(p,xs[3],top,h,.00000145,arms)]
    # The common datum extends through the section and strain diagram only.
    yy=top-h*p.c/S.h
    items.append(line(-5.95,yy,-1.35,yy,GOLD,1.5))
    for x,s in zip(xs,('Sección','Deformación','Whitney','Resultantes')):
        items.append(text(s,x,2.12,27,MUT))
    return group(*items)

def residual_plot(c,lo,hi):
    X=lambda v:-2.65+(v-75)/125*5.3
    Y=lambda v:-.12+v/1000/800*1.45
    items=[]
    for k in (-600,-300,0,300,600):
        yy=Y(k*1000);items.extend([line(-2.65,yy,2.65,yy,GRID,1),text(str(k),-3.14,yy,24,MUT)])
    for v in (75,100,125,150,175,200):
        xx=X(v);items.extend([line(xx,-1.42,xx,1.30,GRID,1),text(str(v),xx,-1.67,24,MUT)])
    items.extend([line(-2.65,-1.42,-2.65,1.30,MUT,2),line(-2.65,Y(0),2.65,Y(0),MUT,2),
                  text('R(c) [kN]',-2.1,1.60,23,MUT),text(f'Intervalo: [{lo:.2f}; {hi:.2f}] mm',.0,2.00,24,GOLD),text('c [mm]',2.08,-2.02,24,MUT)])
    points=[(X(v),Y(response(v).R)) for v in range(75,201)]
    items.extend(line(x,y,X2,Y2,TEAL,2.5) for (x,y),(X2,Y2) in zip(points,points[1:]))
    for v in (lo,hi):
        items.extend([line(X(v),Y(0),X(v),Y(response(v).R),GOLD,2),dot(X(v),Y(response(v).R),GOLD,.065)])
    items.extend([line(X(lo),-1.27,X(hi),-1.27,GOLD,5),
                  dot(X(c),Y(response(c).R),WHITE,.10),line(X(c),Y(0),X(c),Y(response(c).R),WHITE,2)])
    return group(*items)

def state_panel(p,lo,hi):
    # Fixed physical scale throughout the sweep; no per-frame rescaling.
    top=1.3;h=2.55
    return group(section_diagram(p,-1.55,top,h,True),strain_diagram(p,.4,top,h,65),
                 text(f'c = {p.c:.3f} mm',-1.52,2.10,27,GOLD),
                 text(f'T = {p.T/1000:.1f} kN',-1.25,-1.73,23,BLUE),
                 text(f'C = {(p.Cc+p.Cs)/1000:.1f} kN',1.10,-1.73,23,RED),
                 text(f'R = {p.R/1000:+.2f} kN',0,-2.13,28,TEAL))

def phi_plot(et):
    X=lambda v:-2.75+v/.007*5.5
    Y=lambda v:-1.25+(v-.6)/.35*2.75
    items=[]
    for k in range(60,96,5):
        v=k/100; yy=Y(v)
        items.extend([line(-2.75,yy,2.75,yy,GRID,1),text(f'{v:.2f}',-3.12,yy,21,MUT)])
    for v in (0,.002,.004,.005,.007):
        xx=X(v);items.extend([line(xx,-1.25,xx,1.50,GRID,1),text(f'{v:.3f}',xx,-1.52,20,MUT)])
    items.extend([line(-2.75,-1.25,-2.75,1.5,MUT,2),line(-2.75,-1.25,2.75,-1.25,MUT,2),
                  math(r'\phi',-3.12,1.82,32),math(r'\varepsilon_t',2.95,-1.84,28),
                  line(X(0),Y(.65),X(.002),Y(.65),TEAL,4),
                  line(X(.002),Y(.65),X(.005),Y(.9),TEAL,4),
                  line(X(.005),Y(.9),X(.007),Y(.9),TEAL,4),
                  line(X(.004),-1.25,X(.004),1.50,GOLD,2),
                  dot(X(et),Y(phi(et)),GOLD,.10),
                  text('mín. 0.004',X(.004),1.75,21,GOLD),
                  text('Compresión',X(.001),2.03,21,RED),
                  text('Transición',X(.0035),2.03,21,GOLD),
                  text('Tracción',X(.006),2.03,21,BLUE)])
    return group(*items)
