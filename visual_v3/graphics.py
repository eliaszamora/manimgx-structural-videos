"""Engineering graphics from a shared state; all depths use the same vertical datum."""
from engineering import S,response,phi,bisect
from layout import *
from math import pi
from states import residual_label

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
    """Dedicated depth ruler and generous strain panel; no stacked dimension labels."""
    top=1.38; h=3.0; x=-1.95; sx=.30; sc=205
    Y=lambda d:top-h*d/S.h
    X=lambda d:sx+sc*S.ecu*(d/p.c-1)
    w=h*S.b/S.h; ruler=-3.10
    items=[section_diagram(p,x,top,h,False,False),
           line(ruler,top+.05,ruler,Y(S.h)-.20,MUT,2),
           arrow(ruler,Y(S.h)-.20,ruler,Y(S.h)-.42,MUT),
           math('y',ruler+.35,Y(S.h)-.39,42,MUT),
           text('Sección',x,2.06,30,MUT),text('Deformación',1.05,2.06,30,MUT)]
    # Labels lie outside the ruler; stagger the adjacent bottom depths.
    for depth,lab,dy,col in [(0,'0',.12,MUT),(S.dp,"d'",.10,RED),
                             (p.c,'c',-.08,GOLD),(S.d,'d',.08,BLUE),(S.h,'h',-.14,MUT)]:
        yy=Y(depth)
        items.extend([line(ruler-.08,yy,x-w/2,yy,col,1.5),
                      math(lab,ruler-.40,yy+dy,42,col)])
    items.extend([line(sx,top+.10,sx,Y(S.h)+.02,MUT,2),
        polygon([(X(0),top),(sx,top),(sx,Y(p.c))],RED,.25),
        polygon([(sx,Y(p.c)),(sx,Y(S.h)),(X(S.h),Y(S.h))],BLUE,.19),
        line(X(0),top,X(S.h),Y(S.h),WHITE,3),
        line(x+w/2,Y(p.c),sx,Y(p.c),GOLD,2),
        dot(sx,Y(p.c),GOLD,.07),
        line(x+w/2,Y(S.dp),X(S.dp),Y(S.dp),GRID,1.5),
        line(sx,Y(S.dp),X(S.dp),Y(S.dp),RED,3),
        dot(X(S.dp),Y(S.dp),RED,.055),
        line(x+w/2,Y(S.d),sx,Y(S.d),GRID,1.5),
        line(sx,Y(S.d),X(S.d),Y(S.d),BLUE,3),
        dot(X(S.d),Y(S.d),BLUE,.055),
        math(r'-0.003',X(0)-.04,top+.31,39,RED),
        math(r'\varepsilon',sx+.55,top+.12,41,MUT),
        math(r"\varepsilon'_s",sx+.46,Y(S.dp)-.04,37,RED),
        math(r'\varepsilon_s',X(S.d)+.74,Y(S.d)+.12,37,BLUE)])
    # The slope triangle lives OUTSIDE the filled strain region. Its hypotenuse
    # is on the actual strain line; no label is placed inside a shaded polygon.
    d1,d2=245.,420.
    items.extend([line(X(d1),Y(d1),X(d2),Y(d1),GOLD,2),
                  line(X(d2),Y(d1),X(d2),Y(d2),GOLD,2),
                  math(r'\Delta\varepsilon',(X(d1)+X(d2))/2,Y(d1)+.31,38,GOLD),
                  math(r'\Delta y',X(d2)+.46,(Y(d1)+Y(d2))/2,37,GOLD),
                  text('Compresión',-.50,-2.12,29,RED),
                  text('Tracción',1.65,-2.12,29,BLUE)])
    return group(*items)

def related(p,arms=False,focus=''):
    top=1.02; h=2.80
    xs=(-5.25,-2.58,.45,3.60)
    items=[section_diagram(p,xs[0],top,h,True,False),
           strain_diagram(p,xs[1],top,h,85),
           whitney_diagram(p,xs[2],top,h,.85),
           force_diagram(p,xs[3],top,h,.00000145,arms)]
    # The common datum extends through the section and strain diagram only.
    yy=top-h*p.c/S.h
    items.append(line(-5.95,yy,-1.35,yy,GOLD,1.5))
    for x,s,key in zip(xs,('Sección','Deformación','Whitney','Resultantes'),('section','strain','block','forces')):
        active=(focus==key or key=='forces' and focus in ('arms','moment'))
        items.append(text(s,x,2.12,27,GOLD if active else MUT))
    return group(*items)

def residual_plot(c,lo,hi,part='all'):
    X=lambda v:-2.65+(v-75)/125*5.3
    Y=lambda v:-.12+v/1000/800*1.45
    items=[]
    for k in (-600,-300,0,300,600):
        yy=Y(k*1000);items.extend([line(-2.65,yy,2.65,yy,GRID,1),text(str(k),-3.14,yy,24,MUT)])
    for v in (75,100,125,150,175,200):
        xx=X(v);items.extend([line(xx,-1.42,xx,1.30,GRID,1),text(str(v),xx,-1.67,24,MUT)])
    items.extend([line(-2.65,-1.42,-2.65,1.30,MUT,2),line(-2.65,Y(0),2.65,Y(0),MUT,2),
                  text('R(c) [kN]',-2.1,1.60,23,MUT),text('c [mm]',2.08,-2.02,24,MUT)])
    points=[(X(v),Y(response(v).R)) for v in range(75,201)]
    items.extend(line(x,y,X2,Y2,TEAL,2.5) for (x,y),(X2,Y2) in zip(points,points[1:]))
    if part=='base':return group(*items)
    if part=='label':return group(text(f'Intervalo: [{lo:.3f}; {hi:.3f}] mm',.0,2.00,23,GOLD))
    if part=='state':items=[]
    else:items.append(text(f'Intervalo: [{lo:.3f}; {hi:.3f}] mm',.0,2.00,23,GOLD))
    for v in (lo,hi):
        items.extend([line(X(v),Y(0),X(v),Y(response(v).R),GOLD,2),dot(X(v),Y(response(v).R),GOLD,.065)])
    items.extend([line(X(lo),-1.27,X(hi),-1.27,GOLD,5),
                  dot(X(c),Y(response(c).R),WHITE,.10),line(X(c),Y(0),X(c),Y(response(c).R),WHITE,2)])
    return group(*items)

def state_panel(p,lo,hi,part='all'):
    """Stable geometry and legend, numerical labels, and morphable geometry.
    No numeric glyphs are interpolated during bisection."""
    top=1.45; h=1.65; x=-1.50; sx=.60; sc=60
    w=h*S.b/S.h; Y=lambda d:top-h*d/S.h
    X=lambda d:sx+sc*S.ecu*(d/p.c-1)
    left=-2.18; maxlen=3.7; ref=1600000.
    T=p.T/ref*maxlen; Cc=p.Cc/ref*maxlen; Cs=p.Cs/ref*maxlen
    def bar(x,y,w,col):
        return m.Rectangle(width=max(w,.001),height=.19,stroke_color=col,stroke_width=0,fill_color=col,fill_opacity=.9).move_to([x+w/2,y,0])
    base=[m.Rectangle(width=w,height=h,stroke_color=MUT,stroke_width=2,fill_color=GRID,fill_opacity=.25).move_to([x,top-h/2,0]),
          line(sx,top+.12,sx,Y(S.h)-.10,MUT,2),
          text('Tracción',-1.67,-2.22,23,BLUE),text('Hormigón',-.06,-2.22,23,RED),text('Acero sup.',1.70,-2.22,23,GOLD)]
    for dx in (-.36,-.12,.12,.36):base.append(dot(x+dx*w,Y(S.d),BLUE,h*S.diameter/(2*S.h)))
    for dx in (-.28,.28):base.append(dot(x+dx*w,Y(S.dp),RED,h*S.diameter_p/(2*S.h)))
    bh=h*p.a/S.h
    geom=[m.Rectangle(width=w,height=bh,stroke_color=RED,fill_color=RED,fill_opacity=.18,stroke_width=1.3).move_to([x,top-bh/2,0]),
          line(x-w/2-.12,Y(p.c),x+w/2+.12,Y(p.c),GOLD,2),
          polygon([(X(0),top),(sx,top),(sx,Y(p.c))],RED,.24),
          polygon([(sx,Y(p.c)),(sx,Y(S.h)),(X(S.h),Y(S.h))],BLUE,.20),
          line(X(0),top,X(S.h),Y(S.h),WHITE,3),
          line(sx,Y(S.dp),X(S.dp),Y(S.dp),RED,3),
          line(sx,Y(S.d),X(S.d),Y(S.d),BLUE,3),
          bar(left,-.80,T,BLUE),bar(left,-1.45,Cc,RED),bar(left+Cc,-1.45,Cs,GOLD)]
    labels=[text(f'c = {p.c:.3f} mm',-1.20,1.98,29,GOLD),
            text(f'T = {p.T/1000:.1f} kN',-.15,-.48,25,BLUE),
            text(f'C = {(p.Cc+p.Cs)/1000:.1f} kN',-.15,-1.12,25,RED),
            text(f'R = {residual_label(p.R/1000)} kN',0,-1.83,27,TEAL)]
    return group(*(base if part=='base' else geom if part=='geometry' else labels if part=='labels' else base+geom+labels))

def pair_diagram(p,focus):
    # Equivalent couples: equal opposing magnitudes, actual vertical lever arms.
    top=1.45;h=2.85;Y=lambda d:top-h*d/S.h
    items=[]
    for x,F,depth,lab,arm,t,tag,color in [
        (-2.8,p.Cc,p.a/2,r'C_c','z_c',r'T_1','concrete',RED),
        (2.8,p.Cs,S.dp,r"C'_s",'z_s',r'T_2','steel',GOLD)]:
        active=tag==focus or focus=='both'
        col=color if active else MUT
        items.extend([text('Par del hormigón' if tag=='concrete' else 'Par del acero',x,2.12,29,col),
                      line(x,top,x,Y(S.h),GRID,2),
                      force_arrow(x,Y(depth),x-F*.0000022,col),
                      force_arrow(x,Y(S.d),x+F*.0000022,BLUE if active else MUT),
                      math(lab,x-.68,Y(depth)+.33,33,col),
                      math(t,x+.60,Y(S.d)-.35,32,BLUE if active else MUT),
                      dimension(x+1.85,Y(depth),Y(S.d),arm),
                      math(fr'{F/1000:.2f}\ \mathrm{{kN}}',x,-2.04,32,col)])
    return group(*items)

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
                  line(X(0),Y(.65),X(.002),Y(.65),TEAL if et<=.002 else MUT,4),
                  line(X(.002),Y(.65),X(.005),Y(.9),TEAL if .002<et<.005 else MUT,4),
                  line(X(.005),Y(.9),X(.007),Y(.9),TEAL if et>=.005 else MUT,4),
                  line(X(.004),-1.25,X(.004),1.50,GOLD,2),
                  dot(X(et),Y(phi(et)),GOLD,.10),
                  line(X(et),-1.25,X(et),Y(phi(et)),GOLD,1.5),
                  line(-2.75,Y(phi(et)),X(et),Y(phi(et)),GOLD,1.5),
                  text('mín. 0.004',X(.004),1.75,21,GOLD),
                  text('Compresión',X(.001),2.03,21,RED),
                  text('Transición',X(.0035),2.03,21,GOLD),
                  text('Tracción',X(.006),2.03,21,BLUE)])
    return group(*items)

def phi_panel(et):
    p=response(119.8961910183)
    # Hold Mn constant explicitly to isolate the factor, not recompute the section.
    plot=phi_plot(et).scale(.86).move_to([0,.36,0])
    return group(plot,
                 text('Comparación con Mₙ fijo = 368.73 kN·m',0,-1.88,24,MUT),
                 math(fr'\phi\approx {phi(et):.3f}\quad\phi M_n\approx {phi(et)*p.M/1e6:.2f}\ \mathrm{{kN\,m}}',0,-2.25,32,GOLD))
