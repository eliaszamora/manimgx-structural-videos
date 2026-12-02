"""ManimGX auténtico; reloj por fragmento, geometría persistente y fórmulas animadas."""
import json,sys,math,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from model import state,solve,BETA
import manimgx as m
B=Path(__file__).parent
STORY=json.loads((B/'story.json').read_text())
BOARDS=json.loads((B/'derivations.json').read_text())
CLOCK=json.loads(Path(os.environ.get('RC_CLOCK','build_rc/clock.json')).read_text())
SELECT=os.environ.get('RC_CHAPTER','')
BG='#081321'; WHITE='#F3F7FE'; MUT='#9FB4CB'; GRID='#31465E'; TEAL='#4FE5C6'; RED='#FF9C84'; BLUE='#79B5FF'; GOLD='#FFD58D'
def text(s,x,y,size=25,color=WHITE):
    return m.Text(s,font_size=size,font='Noto Sans',color=color).move_to([x,y,0])
def line(x,y,X,Y,col=MUT,w=3):
    return m.Line([x,y,0],[X,Y,0],color=col,stroke_width=w)
def dot(x,y,col,r=.09):
    return m.Dot(point=[x,y,0],radius=r,color=col)
def arrow(x,y,X,Y,col):
    return m.Arrow([x,y,0],[X,Y,0],buff=0,color=col,stroke_width=5)
def group(*items): return m.VGroup(*items)
def curve(points,col=TEAL,w=4):
    ob=m.VMobject(color=col,stroke_width=w)
    ob.set_points_smoothly([[x,y,0] for x,y in points])
    return ob
def equation_row(s,i):
    """Fixed-height board: previous steps never move when new rows appear."""
    f=m.MathTex(s,font_size=48,color=WHITE)
    ratio=min(1.,5.84/max(f.width,1e-6),.78/max(f.height,1e-6))
    if ratio<1.: f.scale(ratio)
    return f.move_to([.40+f.width/2,1.88-.91*i,0])
def active_row(i):
    yy=1.88-.91*i
    return line(.18,yy-.27,.18,yy+.27,GOLD,5)
def section(x=-5.05, top=1.95, width=1.65, height=3.45, c=120., block=False, single=False, dimensions=False):
    y=lambda d:top-height*d/550
    items=[m.Rectangle(width=width,height=height,stroke_color=MUT,stroke_width=2,fill_color=GRID,fill_opacity=.45).move_to([x,top-height/2,0])]
    if block:
        ah=height*BETA*c/550
        items.append(m.Rectangle(width=width,height=ah,stroke_color=RED,stroke_width=2,fill_color=RED,fill_opacity=.32).move_to([x,top-ah/2,0]))
    for dx in (-.57,-.19,.19,.57):
        items.append(dot(x+dx,y(500),BLUE,.08))
    if not single:
        for dx in (-.48,.48):items.append(dot(x+dx,y(60),RED,.075))
    if not dimensions:
        items.extend([line(x-width/2-.18,y(c),x+width/2+.22,y(c),GOLD,2),text('c',x-width/2-.35,y(c),20,GOLD)])
    else:
        items.extend([line(x+1.05,top,x+1.05,y(500)),text('d',x+1.28,(top+y(500))/2,24),line(x+1.65,top,x+1.65,y(60)),text('d′',x+1.91,(top+y(60))/2,24),text('b = 300 mm',x,top-height-.28,22),text('h = 550 mm',x,top-height-.62,22)])
    return group(*items)
def strain(c):
    top=1.95; h=3.45; y=lambda d:top-h*d/550
    # Scale relative to maximum absolute strain so diagrams remain inside their area.
    eps=lambda d:.003*(d/c-1)
    sc=1.25/max(abs(eps(550)),.003)
    x=-2.45; xt=x+sc*eps(0); xb=x+sc*eps(550)
    return group(section(c=c),line(x,top+.12,x,top-h-.12),line(xt,top,xb,top-h,WHITE,4),
        line(x,top,xt,top,RED,3),line(x,y(60),x+sc*eps(60),y(60),RED if eps(60)<0 else BLUE,4),
        line(x,y(500),x+sc*eps(500),y(500),BLUE,4),line(-4.2,y(c),x+.18,y(c),GOLD,2),
        text('−0.003',x-.1,top+.28,21,RED),text('0',x+.2,y(c)+.15,20,GOLD),text('ε′ₛ',x+.45,y(60)+.16,22,RED if eps(60)<0 else BLUE if eps(60)>0 else GOLD),text('εₛ',x+.5,y(500)-.23,22,BLUE))
def forces(c, design=False, arms=False):
    top=1.95; h=3.45; y=lambda d:top-h*d/550
    a=BETA*c; x=-2.8
    # Resultants are scaled proportionally for the example; force convention on right cut face.
    cc=21.25*300*a; cs=(500e6-cc*(500-a/2))/440 if design else 2*math.pi*100*(min(420,600*(1-60/c))-21.25)
    T=cc+cs if design else 4*math.pi*12.5**2*min(420,600*(500/c-1))
    s=1.45/max(cc,abs(cs),T)
    items=[section(c=c,block=True),arrow(x,y(a/2),x-s*cc,y(a/2),RED),arrow(x,y(60),x-s*cs,y(60),GOLD),
      arrow(x,y(500),x+s*T,y(500),BLUE),text('C_c',x-.2,y(a/2)-.28,22,RED),text('C′ₛ',x+.2,y(60)+.27,22,GOLD),text('T',x+s*T-.1,y(500)-.25,25,BLUE)]
    if arms:
        for xx,yy,label in [(-1.12,y(a/2),'z_c'),(-.63,y(60),'z_s')]:
            items += [line(xx,yy,xx,y(500),GOLD,2),line(xx-.10,yy,xx+.10,yy,GOLD,2),line(xx-.10,y(500),xx+.10,y(500),GOLD,2),text(label,xx,(yy+y(500))/2,20,GOLD)]
    if design: items.append(text('Áreas requeridas · esquema',-4.0,-2.1,22,MUT))
    return group(*items)
def plot(kind,k):
    x=-3.85;y=.1
    items=[arrow(-6.25,y,-1.25,y,MUT),arrow(x,-2.05,x,2.2,MUT)]
    if kind=='steel':
        items += [line(-6.1,-1.4,-5.0,-1.4,GOLD,5),line(-5.0,-1.4,-2.7,1.6,GOLD,5),line(-2.7,1.6,-1.4,1.6,GOLD,5),text('−fᵧ',-5.65,-1.75,23,RED),text('+fᵧ',-1.75,1.87,23,BLUE),text('ε',-1.25,-.25,24)]
        ex=[-.8,1.15,1.75][min(k,2)]; ey=max(-1.4,min(1.6,.1+1.5*ex/1.15))
        items.append(dot(x+ex,ey,TEAL,.12))
    elif kind=='phi':
        items += [line(-6.1,-1.0,-4.8,-1.0,GOLD,4),line(-4.8,-1.0,-2.8,1.1,GOLD,4),line(-2.8,1.1,-1.4,1.1,GOLD,4),text('0.65',-5.7,-1.4,22),text('0.90',-1.8,1.48,22),text('0.002',-4.8,-1.85,20),text('0.005',-2.8,-1.85,20)]
    else:
        # Plot on actual affine axes: c=40 to 220; residual in kN.
        X=lambda c:-6.1+4.7*(c-40)/180
        Y=lambda r:.1+r/1e6*1.75
        items=[arrow(-6.1,.1,-1.15,.1,MUT),arrow(-6.1,-2.05,-6.1,2.2,MUT)]
        points=[(X(c),Y(state(c)[0])) for c in range(40,221,2)]
        items += [curve(points,BLUE),text('R(c)',-5.65,2.12,23),text('c [mm]',-1.85,-.25,21)]
        lo,hi=60,180
        for _ in range([0,1,9][min(k,2)]):
            mid=(lo+hi)/2
            if state(mid)[0]>0:lo=mid
            else:hi=mid
        for v in (lo,hi):items += [line(X(v),.1,X(v),Y(state(v)[0]),GOLD,3),dot(X(v),Y(state(v)[0]),GOLD)]
        items += [line(X(lo),-.65,X(hi),-.65,TEAL,5),text(f'[{lo:.1f}, {hi:.1f}]',-3.7,-1.45,25,TEAL)]
    return group(*items)
def visual(kind,k,ident):
    if kind=='beam':
        amp=[0,.95,.95][min(k,2)]
        ys=lambda t:.85-amp*4*t*(1-t)
        items=[]
        for z,col in [(.2,RED),(0,TEAL),(-.2,BLUE)]:
            items.append(curve([(-6+4.8*t,ys(t)+z) for t in [j/50 for j in range(51)]],col,5))
        for x in (-6,-1.2):
            items.append(m.Polygon([x,.6,0],[x-.23,.19,0],[x+.23,.19,0],color=MUT,fill_color=GRID,fill_opacity=1))
        for i in range(1,5):items.append(arrow(-6+i*.96,2,-6+i*.96,ys(i/5)+.3,GOLD))
        if k==2:
            items += [arrow(-3.6,ys(.5)+.2,-4.6,ys(.5)+.2,RED),arrow(-3.6,ys(.5)-.2,-2.6,ys(.5)-.2,BLUE)]
        return group(*items)
    if kind=='compare':
        if k==0:return group(section(x=-4.0,single=True),text('Simple',-4.0,-1.9,29,BLUE))
        return group(section(x=-5.25,single=True),section(x=-2.65),text('Simple',-5.25,-1.9,29,BLUE),text('Doble',-2.65,-1.9,29,RED))
    if kind=='geometry':return section(x=-4.2,dimensions=True)
    if kind=='strain':
        c=([85,120,185,120][min(k,3)] if ident in ('05','06','08') else solve() if ident=='17' else 150)
        if ident=='06':c=[120,45,60][min(k,2)]
        if ident=='08':c=[120,200,200][min(k,2)]
        return strain(c)
    if kind=='block':
        c=200 if ident=='11' else 150
        a=BETA*c; top=1.95; height=3.45*a/550
        if ident=='09' and k==0:
            # Schematic nonlinear compressive stress, not a calibrated material law.
            yc=top-3.45*c/550
            xs=-2.65
            points=[(xs-1.12*(1-(j/32)**2),top-(top-yc)*j/32) for j in range(33)]
            return group(section(c=c),line(xs,top+.1,xs,-1.5),curve(points,RED,4),
                         text('Distribución real',-3.25,-1.92,22,MUT),
                         text('Esquema',-3.25,-2.28,20,MUT))
        return group(section(c=c,block=k>0 or ident=='11'),line(-2.9,top,-2.9,-1.5),
          m.Rectangle(width=1.15,height=height,stroke_color=RED,fill_color=RED,fill_opacity=.45).move_to([-3.475,top-height/2,0]),
          text('q',-3.48,top+.26,24,RED),text('a',-2.6,top-height/2,23,GOLD),arrow(-2.9,top-height/2,-4.05,top-height/2,RED))
    if kind=='circle':
        cx=-3.7;cy=.25;r=1.5;u=[-.95,0,.55,.9][min(k,3)]*r
        # y increases downward in section; screen y increases upward.
        items=[m.Circle(radius=r,color=MUT,fill_color=GRID,fill_opacity=.5).move_to([cx,cy,0])]
        for j in range(65):
            z=-r+2*r*j/64
            if z<=u:
                w=math.sqrt(max(0,r*r-z*z))
                if w>1e-6:items.append(line(cx-w,cy-z,cx+w,cy-z,GOLD,3))
        items += [line(cx-r-.3,cy-u,cx+r+.3,cy-u,RED,4),text('a',cx+r+.48,cy-u,24,RED),line(cx-r,cy,cx+r,cy,MUT,2)]
        return group(*items)
    if kind in ('steel','root','phi'):return plot(kind,k)
    return forces(187.5 if ident in ('19','20') else solve(),design=ident in ('19','20'),arms=ident=='15' or (ident in ('18','19','20') and k>=2))
class DobleArmada(m.Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(text('HORMIGÓN ARMADO  /  FLEXIÓN NOMINAL',0,3.72,20,MUT),line(-6.4,2.65,6.4,2.65,GRID,2),
                 line(-6.4,-2.7,6.4,-2.7,GRID,2),text('Tracción (+)   ·   Compresión (−)   ·   ACI 318-08',0,-3.15,23,MUT))
        for i,(ident,heading,kind,steps) in enumerate(STORY):
            if SELECT and ident != SELECT: continue
            head=text(f'{ident} / {len(STORY)}   {heading}',0,3.15,32)
            v=visual(kind,0,ident)
            self.play(m.FadeIn(head),m.Create(v),run_time=1.35)
            board_header=text('DESARROLLO',3.25,2.32,22,MUT)
            self.add(board_header)
            shown=[]; labels=[]; marker=None
            for k,(_,latex) in enumerate(steps):
                dur=CLOCK[i][k]; spent=1.35 if k==0 else 0.
                if k:
                    new=visual(kind,k,ident)
                    self.play(m.Transform(v,new),run_time=.85);spent+=.85
                page=BOARDS[ident][k]
                assert len(page)<=5
                keep=0
                while keep<min(len(labels),len(page)) and labels[keep]==page[keep]:
                    keep+=1
                removed=shown[keep:]
                if removed:
                    self.play(*[m.FadeOut(eq) for eq in removed],run_time=.25)
                    spent+=.25
                    shown=shown[:keep];labels=labels[:keep]
                for j in range(keep,len(page)):
                    eq=equation_row(page[j],j)
                    self.play(m.Write(eq),run_time=.40);spent+=.40
                    shown.append(eq);labels.append(page[j])
                if page:
                    target=active_row(len(page)-1)
                    if marker is None:
                        marker=target
                        self.play(m.FadeIn(marker),run_time=.2)
                    else:
                        self.play(m.Transform(marker,target),run_time=.2)
                    spent+=.2
                elif marker is not None:
                    self.play(m.FadeOut(marker),run_time=.2);spent+=.2;marker=None
                last=k==len(steps)-1
                if last:
                    assert dur>=spent+.55,(ident,k,dur,spent)
                    self.wait(max(0,dur-spent-.55))
                    anim=[m.FadeOut(v),m.FadeOut(head),m.FadeOut(board_header)]
                    anim.extend(m.FadeOut(eq) for eq in shown)
                    if marker is not None:anim.append(m.FadeOut(marker))
                    self.play(*anim,run_time=.55)
                else:
                    assert dur>=spent,(ident,k,dur,spent)
                    self.wait(max(0,dur-spent))
