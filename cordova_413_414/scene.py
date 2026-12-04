"""Source-grounded class; independent state model and reused visual_v3 layout."""
import json,os,sys
from pathlib import Path
from math import exp
B=Path(__file__).resolve().parent
sys.path.insert(0,str(B.parent/'visual_v3'))
from layout import *
from model import solve,verify,b,h,d,dp,dt,fy
STORY=json.loads((B/'story.json').read_text())
PREVIEW=os.getenv('DESIGN_PREVIEW')=='1'
LEFT=Box(-3.37,.0,6.42,4.84);RIGHT=Box(3.40,.0,6.10,4.84)
def beam(p,x=0,top=1.45,H=3.0,labels=True):
    Y=lambda y:top-H*y/h
    W=H*b/h
    a=p['a'];c=p['c'];items=[m.Rectangle(width=W,height=H,stroke_color=MUT,stroke_width=2,fill_color=GRID,fill_opacity=.20).move_to([x,top-H/2,0]),
    m.Rectangle(width=W,height=H*a/h,stroke_width=0,fill_color=RED,fill_opacity=.24).move_to([x,top-H*a/h/2,0]),
    line(x-W/2,Y(c),x+W/2,Y(c),TEAL,2)]
    n=0 if p['Ap']==0 else (3 if p['Ap']>=1470 else 2)
    for i in range(n):
        xx=x+W*(i/(max(1,n-1))-.5)*.65
        items.append(dot(xx,Y(p['depth']),GOLD,.065))
    for xx in (-.30,0,.30):
        for y in (482,538):
            items.append(dot(x+W*xx,Y(y),BLUE,.06))
    if labels:
        items.extend([math('a',x-W/2-.42,Y(a),44,RED),math('c',x+W/2+.42,Y(c),44,TEAL)])
    return group(*items)
def section(p):
    top=1.42;H=3.05;Y=lambda y:top-H*y/h
    items=[beam(p,-2.05,top,H),text('Sección',-2.05,2.05,28,MUT),
    text('Deformación',.02,2.05,28,MUT),text('Fuerzas',2.02,2.05,28,MUT),
    line(.0,top,.0,Y(h),MUT,1.5),line(-.58,top, .58,Y(h),TEAL,3)]
    # exact strain ratio: left magnitude from top, right via neutral position.
    k=.0028; scale=0.82/max(.003,abs(.003*(h/p['c']-1)))
    e=lambda y:.003*(y/p['c']-1)*scale
    items=items[:-1]+[line(e(0),top,e(h),Y(h),TEAL,3),dot(0,Y(p['c']),TEAL,.048)]
    for depth,col in ((p['depth'],GOLD),(d,BLUE)):
        items.append(line(0,Y(depth),e(depth),Y(depth),col,2))
    # common scale for both examples; compression left, tension right
    for F,y,col,label,sg in ((p['C'],p['a']/2,RED,'C_c',-1),(p['S'],p['depth'],GOLD,'C_s',-1),(p['T'],d,BLUE,'T',1)):
        if abs(F)>1000:items.append(arrow(2.05,Y(y),2.05+sg*F/1.35e6,Y(y),col))
    items.extend([math('-0.003',-.48,1.70,26,RED),math(r'\varepsilon_s',.63,-1.96,29,BLUE),
        math('C_c',2.10,.02,29,RED),math('C_s',2.10,1.72,29,GOLD),math('T',2.35,-1.96,29,BLUE),
        text(f"a={p['a']:.1f} mm · c={p['c']:.1f} mm",-.60,-2.34,25,MUT)])
    return group(*items)
def compare(focus):
    As=1400 if focus=='moderate' else 3500;A=980 if focus=='moderate' else 1470
    p0,p1=solve(0,As),solve(A,As)
    items=[]
    for x,p,label in [(-1.65,p0,'Sin acero superior'),(1.65,p1,'Con acero superior')]:
        items.extend([text(label,x,2.03,27,MUT),beam(p,x,1.52,2.85),
        text(f"c = {p['c']:.1f} mm",x,-1.64,28,TEAL),text(f"fs = {p['fs']:.0f} MPa",x,-2.05,27,BLUE)])
    return group(*items)
def pairs(p):
    top=1.4;H=2.75;Y=lambda y:top-H*y/h
    items=[]
    for x,F,depth,tag,color in [(-1.55,p['S'],dp,'Acero–acero',GOLD),(1.55,p['C'],p['a']/2,'Hormigón–acero',RED)]:
        items.extend([text(tag,x,2.0,27,MUT),line(x,top,x,Y(h),GRID,2),
        arrow(x,Y(depth),x-F/1.3e6,Y(depth),color),arrow(x,Y(d),x+F/1.3e6,Y(d),BLUE),
        line(x+.85,Y(depth),x+.85,Y(d),MUT,1.5),
        text(f"{F/1000:.1f} kN",x,-1.7,27,color),text(f"z = {d-depth:.1f} mm",x,-2.1,25,MUT)])
    return group(*items)
def plot(kind):
    # Axes and all data derived from model except explicitly qualitative deflection.
    x0,y0=-2.10,-1.53;W,H=4.60,3.08
    items=[line(x0,y0,x0+W,y0,MUT,2),line(x0,y0,x0,y0+H,MUT,2)]
    if kind=='strength':
        As=1400;ref=solve(0,As)['M'];vals=[solve(As*i/20,As)['M']/ref for i in range(21)]
        ymax=max(1.10,max(vals)+.01); ymin=1
        for v in (1,1.05,1.10):
            yy=y0+H*(v-ymin)/(ymax-ymin)
            if yy<=y0+H:
                # Reserve a separate tick-label lane outside the axis and grid.
                items.extend([line(x0+.08,yy,x0+W,yy,GRID,1),text(f'{v:.2f}',x0-.76,yy,26,MUT)])
        for i in range(20):items.append(line(x0+W*i/20,y0+H*(vals[i]-ymin)/(ymax-ymin),x0+W*(i+1)/20,y0+H*(vals[i+1]-ymin)/(ymax-ymin),TEAL,4))
        items.extend([math(r'M_n/M_{n,0}',0,2.06,30,MUT),math(r"\rho'/\rho",.30,-2.00,33,MUT),text('0',x0,-2.00,26,MUT),text('1',x0+W,-2.00,26,MUT),text('Ejemplo: As=1400 mm²',0,-2.45,25,MUT)])
    elif kind=='deflection':
        for col,k in ((RED,1.0),(TEAL,.5)):
            points=[(x0+W*i/30,y0+.5+2.3*k*(1-exp(-3*i/30))) for i in range(31)]
            for A,B in zip(points,points[1:]):items.append(line(*A,*B,col,3))
        items.extend([text('Flecha',-2.40,1.78,28,MUT),text('Sin acero superior',-1.50,2.28,25,RED),text('Con acero superior',1.55,2.28,25,TEAL),text('Tiempo',1.92,-1.93,25,MUT),text('Esquema cualitativo · sin escala',0,-2.40,23,MUT)])
    elif kind=='phi':
        for i in range(50):
            e=i*.007/50;ee=(i+1)*.007/50
            f=lambda v:max(.65,min(.9,.65+.25*(v-.002)/.003))
            items.append(line(x0+W*e/.007,y0+H*(f(e)-.60)/.35,x0+W*ee/.007,y0+H*(f(ee)-.60)/.35,TEAL,3))
        for e in (.002,.004,.005):
            x=x0+W*e/.007;items.extend([line(x,y0,x,y0+H,GRID,1),text(f'{e:.3f}',x,-2.05,21,MUT)])
        for f in (.65,.90):items.append(text(f'{f:.2f}',x0-.76,y0+H*(f-.60)/.35,26,MUT))
        items.extend([math(r'\phi',-2.1,1.95,33,MUT),math(r'\varepsilon_t',2.40,-2.48,28,MUT)])
    return group(*items)
def bars(kind):
    p0,p1=(solve(0,2940),solve(1470)) if kind=='ductility' else (solve(980),solve(1470))
    if kind=='ductility':
        a=[.003/p0['c']*1e6,.003/p1['c']*1e6];title='Curvatura última (1/km)';labels=['Sin acero sup.','3 barras sup.']
    else:
        a=[p0['design'],p1['design']];title='Resistencia de diseño (kN·m)';labels=['2 barras sup.','3 barras sup.']
    mx=max(a)*1.16;items=[text(title,0,2.0,27,MUT),line(-2.5,-1.45,2.5,-1.45,MUT,2)]
    for x,v,lab,col in zip((-1.35,1.35),a,labels,(BLUE,TEAL)):
        H=2.7*v/mx
        items.extend([m.Rectangle(width=1.15,height=H,fill_color=col,fill_opacity=.75,stroke_width=0).move_to([x,-1.45+H/2,0]),text(f'{v:.2f}',x,-1.12+H,30,col),text(lab,x,-1.92,25,MUT)])
    return group(*items)
def stirrups():
    p=solve(980);items=[beam(p,-1.55,1.45,3.0),m.Rectangle(width=1.03,height=2.75,stroke_color=TEAL,stroke_width=3,fill_opacity=0).move_to([-1.55,-.05,0]),
    text('Sección',-1.55,2.04,28,MUT)]
    for y in (-1.0,1.0):items.append(line(.10,y,2.65,y,GOLD,4))
    for x in (.25,.8,1.35,1.9,2.45):items.append(line(x,-1.2,x,1.2,TEAL,3))
    items.extend([text('Vista lateral',1.45,2.04,28,MUT),text('Estribos',1.45,-1.9,28,TEAL)])
    return group(*items)
def critical():
    return group(text('Misma área no implica',0,1.55,29,MUT),text('misma fuerza',0,1.12,34,WHITE),
      arrow(-.9,.25,-2.55,.25,GOLD),arrow(-.9,-.85,.20,-.85,BLUE),
      math(r"A'_sf_y",.50,.57,34,GOLD),math(r"A'_sf_s",.90,-.82,34,BLUE),
      text('Esquema de magnitudes',0,-1.8,25,MUT))
def panel(ch,b):
    k=ch['visual'];f=b['focus']
    p=solve(int(f)) if f.isdigit() else solve(980)
    if k=='section':o=section(p)
    elif k=='compare':o=compare(f)
    elif k=='pairs':o=pairs(p)
    elif k in ('strength','deflection','phi'):o=plot(k)
    elif k in ('ductility','results'):o=bars(k)
    elif k=='stirrups':o=stirrups()
    else:o=critical()
    return LEFT.fit(o,minimum=.58)
def equations(ch,b):
    return board_rows(b['eq'],RIGHT,slots=4,colors=[TEAL if i==len(b['eq'])-1 else WHITE for i in range(len(b['eq']))])
def preflight():
    verify();validate_templates()
    for ch in STORY:
        for b in ch['beats']:
            assert 1<=len(b['eq'])<=4
            panel(ch,b);equations(ch,b)
class CordovaLesson(m.Scene):
    def construct(self):
        self.camera.background_color=BG
        print('CORDOVA PREFLIGHT START',flush=True);preflight()
        print('CORDOVA PREFLIGHT END',flush=True)
        clock=None if PREVIEW else json.loads(Path('cordova_build/clock.json').read_text())
        for i,ch in enumerate(STORY):
            if PREVIEW:
                for j,b in enumerate(ch['beats']):
                    print(f'CORDOVA PREVIEW {i+1}/{j+1} {ch["visual"]} {b["focus"]}',flush=True)
                    # FadeOut disposes native shape handles; allocate fresh chrome per beat.
                    items=[chrome(ch['section'],ch['title'],ch['footer']),panel(ch,b)]+equations(ch,b)
                    print('CORDOVA PREVIEW BUILT',flush=True)
                    # VQ-029: serialize independent native objects, not simultaneous fades.
                    for o in items:self.play(m.FadeIn(o),run_time=.2)
                    self.wait(.6)
                    for o in items:self.play(m.FadeOut(o),run_time=.2)
                continue
            frame=chrome(ch['section'],ch['title'],ch['footer'])
            self.add(frame);pic=None;rows=[];previous=[];focus=None
            for j,b in enumerate(ch['beats']):
                spent=0.
                if pic is None:
                    pic=panel(ch,b);self.play(m.FadeIn(pic),run_time=1.15);spent+=1.15
                    self.wait(1.25);spent+=1.25
                elif b['focus']!=focus:
                    self.play(m.FadeOut(pic),run_time=.35);spent+=.35
                    pic=panel(ch,b);self.play(m.FadeIn(pic),run_time=.85);spent+=.85
                keep=0
                while keep<min(len(previous),len(b['eq'])) and previous[keep]==b['eq'][keep] and keep!=len(previous)-1 and keep!=len(b['eq'])-1:keep+=1
                if rows[keep:]:
                    for o in rows[keep:]:
                        self.play(m.FadeOut(o),run_time=.2);spent+=.2
                rows=rows[:keep]
                for o in equations(ch,b)[keep:]:
                    self.play(m.FadeIn(o),run_time=.9);spent+=.9
                    self.wait(.55);spent+=.55;rows.append(o)
                previous=b['eq'];focus=b['focus'];end=j==len(ch['beats'])-1
                exit_time=.2*(2+len(rows)) if end else 0.
                rest=clock[i][j]-spent-exit_time
                assert rest>=2.75-1e-6,(i,j,rest)
                print(f'PACE chapter={i+1} beat={j+1} animation={spent:.2f}s read_hold={rest:.2f}s',flush=True)
                self.wait(rest)
                if end:
                    for o in [frame,pic]+rows:self.play(m.FadeOut(o),run_time=.2)
