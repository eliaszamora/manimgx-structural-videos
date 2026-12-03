"""Independent theory-only flexural design lesson, using audited V3 primitives."""
import json,os,sys
from pathlib import Path
B=Path(__file__).resolve().parent
sys.path.insert(0,str(B.parent/'visual_v3'))
from layout import *
from graphics import compatibility,related,section_diagram,whitney_diagram,force_arrow,dimension,phi_plot
from engineering import response,verify
from design_model import verify as verify_design

STORY=json.loads((B/'story.json').read_text())
PREVIEW=os.getenv('DESIGN_PREVIEW')=='1'
P=response(119.8961910183)
# Illustrative geometry only. Areas in these schematic sketches are not bar schedules.
def anchored(obj,w,h):
    return group(m.Rectangle(width=w,height=h,stroke_width=0,fill_opacity=0),obj)

def sketch(x=0,double=True,top=1.35,h=2.65,stirrup=False,fraction=.22):
    w=h*300/550
    things=[m.Rectangle(width=w,height=h,stroke_color=MUT,stroke_width=2,fill_color=GRID,fill_opacity=.25).move_to([x,top-h/2,0]),
            m.Rectangle(width=w,height=h*fraction,stroke_width=0,fill_color=RED,fill_opacity=.25).move_to([x,top-h*fraction/2,0])]
    if stirrup:
        things.append(m.Rectangle(width=w-.22,height=h-.26,stroke_color=TEAL,stroke_width=2,fill_opacity=0).move_to([x,top-h/2,0]))
    for dx in (-.36,-.12,.12,.36):things.append(dot(x+w*dx,top-h*500/550,BLUE,.065))
    if double:
        for dx in (-.28,.28):things.append(dot(x+w*dx,top-h*60/550,RED,.06))
    return group(*things)
def compare():
    return group(sketch(-1.70,False),sketch(1.70,True),
                 text('Simple',-1.70,1.94,32,MUT),text('Doble',1.70,1.94,32,MUT),
                 math('A_s',-1.70,-1.82,36,BLUE),math(r"A_s,\ A'_s",1.70,-1.82,36,GOLD),
                 text('Esquema de capas',0,-2.28,24,MUT))
def steel_plot():
    # Normalized coordinates, exactly bilinear.
    x0=0.;y0=0.;sx=1.45;sy=1.30
    return group(line(-2.65,0,2.65,0,MUT,2),line(0,-1.85,0,1.85,MUT,2),
                 line(-2.45,-sy,-sx,-sy,RED,4),line(-sx,-sy,sx,sy,TEAL,4),
                 line(sx,sy,2.45,sy,BLUE,4),
                 line(-sx,-sy,-sx,0,GRID,1.5),line(sx,0,sx,sy,GRID,1.5),
                 math(r'-f_y',-2.36,-1.68,35,RED),math(r'f_y',2.25,1.64,35,BLUE),
                 math(r'-\varepsilon_y',-1.48,.29,32,MUT),math(r'\varepsilon_y',1.45,-.29,32,MUT),
                 math(r'\varepsilon',2.86,-.29,36,MUT),math('f',.27,1.92,36,MUT),
                 text('Modelo elastoplástico ideal',0,-2.25,25,MUT))
def block_panel():
    return group(section_diagram(P,-1.65,.90,2.65,True,False),
                 whitney_diagram(P,1.45,.90,2.65,1.10),
                 text('Sección',-1.65,2.20,30,MUT),text('Bloque bruto',1.02,2.20,30,MUT),
                 math(r"A'_s",-1.62,-2.13,36,GOLD),math(r'C_c=qba',1.12,-2.13,36,RED))
def pairs_panel(focus):
    # Proportional arrows from a balanced reference state; no numerical example.
    top=1.34; h=2.75;Y=lambda depth:top-h*depth/550
    items=[]
    for x,F,dep,lab,arm,t,tag,col in [(-2.65,P.Cc,P.a/2,'C_c','z_c','T_1','concrete',RED),
          (2.65,P.Cs,60,"C'_s",'z_s','T_2','steel',GOLD)]:
        color=col if focus==tag or focus=='both' else MUT
        items.extend([text('Hormigón' if tag=='concrete' else 'Acero superior',x,2.03,30,color),
                      line(x,top,x,Y(550),GRID,2),
                      force_arrow(x,Y(dep),x-F*.0000022,color),
                      force_arrow(x,Y(500),x+F*.0000022,BLUE if color!=MUT else MUT),
                      math(lab,x-.68,Y(dep)+.35,35,color),
                      math(t,x+.65,Y(500)-.36,35,BLUE),
                      dimension(x+1.85,Y(dep),Y(500),arm)])
    return group(*items)
def verify_panel():
    return group(sketch(-.3,True,top=1.45,h=3.15,stirrup=True),
                 text('Armadura y estribo',-.3,2.10,30,MUT),
                 math(r"A'_{s,\mathrm{prov}}",1.50,.88,34,RED),
                 math(r"A_{s,\mathrm{prov}}",1.52,-1.36,34,BLUE),
                 text('Distribución esquemática',0,-2.20,25,MUT))
def single_panel():
    p=response(187.5)
    return group(sketch(-1.55,False,top=.90,fraction=p.a/550),whitney_diagram(p,1.35,.90,2.65,.95),
                 math('A_{s1}',-1.55,-2.13,36,BLUE),math('C_c',.9,-2.13,36,RED),
                 text('Primer par',0,2.20,32,MUT))

LEFT=Box(-3.35,.05,6.55,4.72);RIGHT=Box(3.42,.05,5.95,4.72)
TOP=Box(0,.64,12.8,3.65);BOTTOM=Box(0,-2.13,12.8,1.42)
def panel(ch,b):
    key=ch['visual']
    if key=='related':return TOP.fit(anchored(related(P,True,'arms'),13.2,4.3),minimum=.65)
    if key=='pairs':return TOP.fit(anchored(pairs_panel(b['focus'] or 'both'),11.8,4.4),minimum=.65)
    if key=='compare':o=compare()
    elif key=='compat':o=compatibility(P)
    elif key=='steel':o=steel_plot()
    elif key=='block':o=block_panel()
    elif key=='phi':o=phi_plot(.004 if b['focus']=='min' else .005)
    elif key=='single':o=single_panel()
    else:o=verify_panel()
    return LEFT.fit(o,minimum=.65)
def equations(ch,b):
    wide=ch['visual'] in ('related','pairs')
    return board_rows(b['eq'],BOTTOM if wide else RIGHT,columns=2 if wide else 1,
                      slots=4 if wide else 5,colors=[TEAL if i==len(b['eq'])-1 else WHITE for i in range(len(b['eq']))])
def preflight():
    verify();verify_design();validate_templates()
    for ch in STORY:
        for b in ch['beats']:
            assert 1<=len(b['eq'])<=4
            panel(ch,b);equations(ch,b)
    print('DESIGN: symbolic story and bounds preflight passed',flush=True)
class FlexureDesign(m.Scene):
    def construct(self):
        self.camera.background_color=BG
        preflight()
        clock=None if PREVIEW else json.loads(Path('flexure_design_build/clock.json').read_text())
        for i,ch in enumerate(STORY):
            if PREVIEW:
                for b in ch['beats']:
                    items=[chrome(ch['section'],ch['title'],ch['footer']),panel(ch,b)]+equations(ch,b)
                    self.play(*[m.FadeIn(o) for o in items],run_time=.2)
                    self.wait(.6);self.play(*[m.FadeOut(o) for o in items],run_time=.2)
                continue
            frame=chrome(ch['section'],ch['title'],ch['footer'])
            self.add(frame);pic=None;rows=[];previous=[];prev_focus=None
            for k,b in enumerate(ch['beats']):
                spent=0.
                if pic is None:
                    pic=panel(ch,b);self.play(m.FadeIn(pic),run_time=1.15);spent+=1.15
                    self.wait(1.25);spent+=1.25
                elif ch['visual'] in ('phi','pairs') and prev_focus!=b['focus']:
                    # Discrete states: no interpolated numbers or false physical motion.
                    self.play(m.FadeOut(pic),run_time=.35);spent+=.35
                    pic=panel(ch,b);self.play(m.FadeIn(pic),run_time=.85);spent+=.85
                keep=0
                while keep<min(len(previous),len(b['eq'])) and previous[keep]==b['eq'][keep] and keep!=len(previous)-1 and keep!=len(b['eq'])-1:keep+=1
                if rows[keep:]:
                    self.play(*[m.FadeOut(o) for o in rows[keep:]],run_time=.45);spent+=.45
                rows=rows[:keep]
                targets=equations(ch,b)
                for o in targets[keep:]:
                    self.play(m.FadeIn(o),run_time=.9);spent+=.9
                    self.wait(.55);spent+=.55;rows.append(o)
                previous=b['eq'];prev_focus=b['focus']
                end=k==len(ch['beats'])-1
                rest=clock[i][k]-spent-(.8 if end else 0)
                assert rest>=2.75-1e-6,(i,k,rest)
                print(f'PACE chapter={i+1} beat={k+1} animation={spent:.2f}s read_hold={rest:.2f}s',flush=True)
                self.wait(rest)
                if end:self.play(*[m.FadeOut(o) for o in [frame,pic]+rows],run_time=.8)
