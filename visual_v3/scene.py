"""Native ManimGX visual v3; preview mode shares the exact pilot scene composition."""
import json,os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from layout import *
from engineering import response,phi,bisect,verify
from graphics import compatibility,related,state_panel,residual_plot,phi_panel,pair_diagram
from states import load_story,verify_states
B=Path(__file__).parent
STORY=load_story()
PREVIEW=os.getenv('V3_PREVIEW')=='1'
def anchored(obj,w,h):
    # Invisible fixed viewport keeps the diagram scale and origin stable between
    # states, even when a changing numeric label alters its natural bounds.
    anchor=m.Rectangle(width=w,height=h,stroke_width=0,fill_opacity=0)
    return group(anchor,obj)

def panels(ch,b):
    kind=ch['kind']
    if kind=='deduction':
        return [TEMPLATES[kind]['visual'].fit(anchored(compatibility(response(b['c'])),8.5,4.8),minimum=.65)]
    if kind=='dynamic':
        a=TEMPLATES[kind]
        p=response(b['c'])
        # Indices 0,1: fixed; 2,3: geometric; 4,5: numeric.
        def plot(part):return a['plot'].fit(anchored(residual_plot(b['c'],b['lo'],b['hi'],part=part),7.5,4.8),minimum=.65)
        def panel(part):return a['visual'].fit(anchored(state_panel(p,b['lo'],b['hi'],part=part),5.8,4.8),minimum=.65)
        return [plot('base'),panel('base'),plot('state'),panel('geometry'),plot('label'),panel('labels')]
    if kind=='related':
        return [TEMPLATES[kind]['visual'].fit(anchored(related(response(b['c']),b['arms'],b.get('focus','')),13.2,4.3),minimum=.65)]
    if kind=='pairs':
        return [TEMPLATES['related']['visual'].fit(anchored(pair_diagram(response(b['c']),b['focus']),11.8,4.8),minimum=.65)]
    return [TEMPLATES['phi']['visual'].fit(anchored(phi_panel(b['et']),7.2,4.9),minimum=.65)]

def row_colors(ch,b):
    colors=[]
    for s in b['eq']:
        if s.startswith('z_c=') or s.startswith('C_c='):colors.append(RED)
        elif s.startswith('z_s=') or s.startswith("C'_s="):colors.append(GOLD)
        elif s.startswith('T='):colors.append(BLUE)
        elif s.startswith('M_n=') or s.startswith('R(c'):colors.append(TEAL)
        else:colors.append(WHITE)
    return colors

def equations(ch,b):
    kind=ch['kind'];colors=row_colors(ch,b)
    if kind in ('deduction','phi'):
        return board_rows(b['eq'],TEMPLATES[kind]['equations'],slots=5,colors=colors)
    template='related' if kind=='pairs' else kind
    return board_rows(b['eq'],TEMPLATES[template]['equations'],columns=2,slots=2 if kind=='dynamic' else 4,colors=colors)

from pacing import INTRO, TRANSITION, STEP_HOLD, WRITE, READ, OUTRO, MIN_HOLD

def stages(ch,prev,b,k):
    if ch['kind']=='deduction' and prev['c']!=b['c']:
        return [dict(b,c=prev['c']+(b['c']-prev['c'])*i/6) for i in range(1,7)]
    return [b]

def physical_key(ch,b):
    return tuple(b.get(key) for key in ('c','lo','hi','arms','et','focus','phase'))

def preflight():
    verify();verify_states();validate_templates()
    for ch in STORY:
        for i,b in enumerate(ch['beats']):
            assert 1<=len(b['eq'])<=(5 if ch['kind'] in ('deduction','phi') else 4)
            panels(ch,b);equations(ch,b)
            if i:
                for sample in stages(ch,ch['beats'][i-1],b,i):
                    panels(ch,sample)
    print('Visual object bounds, template intersections and sampled-state checks passed',flush=True)

class VisualPilot(m.Scene):
    def construct(self):
        self.camera.background_color=BG
        preflight()
        clock=None if PREVIEW else json.loads(Path('visual_v3_build/clock.json').read_text())
        for i,ch in enumerate(STORY):
            frame=chrome(ch['section'],ch['title'],ch['footer'])
            if PREVIEW:
                # One full composition per beat, inspectable before the voiced pilot.
                for b in ch['beats']:
                    frame=chrome(ch['section'],ch['title'],ch['footer'])
                    items=[frame]+panels(ch,b)+equations(ch,b)
                    # Explicit animations avoid relying on static add/remove
                    # sampling in the renderer. 3+9+3 frames at 15 fps.
                    self.play(*[m.FadeIn(o) for o in items],run_time=.2)
                    self.wait(.6)
                    self.play(*[m.FadeOut(o) for o in items],run_time=.2)
                continue
            self.add(frame)
            drawn=[];shown=[];previous=[]
            for k,b in enumerate(ch['beats']):
                spent=0.
                if ch['kind']=='dynamic':
                    # Fixed section and axes survive; only numeric labels are replaced.
                    # Morph geometry without displaying inconsistent numbers.
                    targets=panels(ch,b); eqs=equations(ch,b)
                    if k:
                        # Never fade fixed geometry or the residual curve. Remove
                        # numbers first, morph only corresponding geometry, then
                        # reveal fresh labels from the same verified state.
                        self.play(*[m.FadeOut(o) for o in drawn[4:]+shown],run_time=.35)
                        spent+=.35
                        animations=[m.Transform(drawn[2],targets[2])]
                        if ch['beats'][k-1]['c']!=b['c']:
                            animations.append(m.Transform(drawn[3],targets[3]))
                        self.play(*animations,run_time=TRANSITION);spent+=TRANSITION
                        drawn=drawn[:4]+targets[4:]
                        self.play(*[m.FadeIn(o) for o in drawn[4:]+eqs],run_time=.45)
                        spent+=.45
                    else:
                        drawn=targets
                        self.play(*[m.FadeIn(o) for o in drawn+eqs],run_time=INTRO);spent+=INTRO
                    shown=eqs;previous=b['eq']
                    print('STATE '+json.dumps({'chapter':i+1,'beat':k+1,'c':b['c'],'lo':b['lo'],'hi':b['hi'],'phase':b['phase'],'iteration':b['iteration'],'eq':b['eq'],'stable_after':spent}),flush=True)
                    self.wait(STEP_HOLD);spent+=STEP_HOLD
                else:
                    if k==0:
                        drawn=panels(ch,b)
                        self.play(*[m.FadeIn(o) for o in drawn],run_time=INTRO);spent+=INTRO
                        self.wait(STEP_HOLD);spent+=STEP_HOLD
                    elif physical_key(ch,ch['beats'][k-1])!=physical_key(ch,b):
                        # Remove obsolete numerical expressions before physical change.
                        if ch['kind']=='phi':
                            keep=min(4,len(shown))
                            if shown[keep:]:
                                self.play(*[m.FadeOut(o) for o in shown[keep:]],run_time=.45);spent+=.45
                            shown=shown[:keep];previous=previous[:keep]
                            self.play(*[m.FadeOut(o) for o in drawn],run_time=.35);spent+=.35
                            drawn=panels(ch,b)
                            self.play(*[m.FadeIn(o) for o in drawn],run_time=.75);spent+=.75
                            self.wait(STEP_HOLD);spent+=STEP_HOLD
                        else:
                            samples=stages(ch,ch['beats'][k-1],b,k)
                            for sample in samples:
                                next_items=panels(ch,sample)
                                duration=.65 if len(samples)>1 else TRANSITION
                                hold=.20 if len(samples)>1 else STEP_HOLD
                                self.play(*[m.Transform(o,n) for o,n in zip(drawn,next_items)],run_time=duration)
                                self.wait(hold);spent+=duration+hold
                    targets=equations(ch,b)
                    keep=0
                    while keep<min(len(previous),len(b['eq'])) and previous[keep]==b['eq'][keep]:
                        keep+=1
                    if shown[keep:]:
                        self.play(*[m.FadeOut(o) for o in shown[keep:]],run_time=.45);spent+=.45
                    shown=shown[:keep]
                    for o in targets[keep:]:
                        self.play(m.FadeIn(o) if b['eq'][len(shown)]=="M_n=C_cz_c+C'_sz_s" else m.Write(o),run_time=WRITE);spent+=WRITE;shown.append(o)
                        self.wait(READ);spent+=READ
                    previous=b['eq']
                end=k==len(ch['beats'])-1
                rest=clock[i][k]-spent-(OUTRO if end else 0.)
                assert rest>=MIN_HOLD-1e-6,(i,k,rest)
                print(f'PACE chapter={i+1} beat={k+1} animation={spent:.2f}s read_hold={rest:.2f}s',flush=True)
                self.wait(rest)
                if end:
                    self.play(*[m.FadeOut(o) for o in [frame]+drawn+shown],run_time=OUTRO)
