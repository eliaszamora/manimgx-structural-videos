"""Native ManimGX visual v3; preview mode shares the exact pilot scene composition."""
import json,os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from layout import *
from engineering import response,phi,bisect,verify
from graphics import compatibility,related,state_panel,residual_plot,phi_plot
B=Path(__file__).parent
STORY=json.loads((B/'pilot_story.json').read_text())
PREVIEW=os.getenv('V3_PREVIEW')=='1'
def anchored(obj,w,h):
    # Invisible fixed viewport keeps the diagram scale and origin stable between
    # states, even when a changing numeric label alters its natural bounds.
    anchor=m.Rectangle(width=w,height=h,stroke_width=0,fill_opacity=0)
    return group(anchor,obj)

def panels(ch,beat):
    kind=ch['kind']
    if kind=='deduction':
        return [TEMPLATES[kind]['visual'].fit(anchored(compatibility(response(beat['c'])),6.4,4.6),minimum=.65)]
    if kind=='dynamic':
        a=TEMPLATES[kind]
        return [a['visual'].fit(anchored(state_panel(response(beat['c']),beat['lo'],beat['hi']),5.4,4.8),minimum=.65),
                a['plot'].fit(anchored(residual_plot(beat['c'],beat['lo'],beat['hi']),6.6,4.2),minimum=.65)]
    if kind=='related':
        return [TEMPLATES[kind]['visual'].fit(anchored(related(response(beat['c']),beat['arms']),13.2,4.3),minimum=.65)]
    # Numerical chart with a separate explanation column.
    return [TEMPLATES['deduction']['visual'].fit(anchored(phi_plot(beat['et']),7.0,4.6),minimum=.65)]
def equations(ch,beat):
    kind=ch['kind']
    if kind in ('deduction','phi'):return board_rows(beat['eq'],TEMPLATES['deduction']['equations'])
    return board_rows(beat['eq'],TEMPLATES[kind]['equations'],columns=2)

# Shared timing constants. Voice slots are extended, never sped up or truncated.
from pacing import INTRO, TRANSITION, STEP_HOLD, WRITE, READ, OUTRO, MIN_HOLD

def stages(ch,prev,beat,k):
    """Each discrete state is calculated, not an arbitrary visual morph."""
    if ch['kind']=='deduction' and prev['c']!=beat['c']:
        return [dict(beat,c=prev['c']+(beat['c']-prev['c'])*i/6) for i in range(1,7)]
    if ch['kind']=='dynamic' and k==1:
        return [dict(beat,hi=180),beat]
    if ch['kind']=='dynamic' and k==2:
        return [dict(beat,c=c,lo=lo,hi=hi) for lo,hi,c,r in bisect()[1:4]]+[beat]
    if ch['kind']=='phi' and prev['et']!=beat['et']:
        return [dict(beat,et=et) for et in (.003,.004,.005)]
    return [beat]

def physical_key(ch,b):
    return tuple(b.get(key) for key in ('c','lo','hi','arms','et'))

def preflight():
    verify();validate_templates()
    for ch in STORY:
        for i,b in enumerate(ch['beats']):
            assert 1<=len(b['eq'])<=(5 if ch['kind']=='deduction' else 4)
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
                if k==0:
                    initial=dict(b,c=75) if ch['kind']=='dynamic' else b
                    drawn=panels(ch,initial)
                    self.play(*[m.FadeIn(o) for o in drawn],run_time=INTRO);spent+=INTRO
                    self.wait(STEP_HOLD);spent+=STEP_HOLD
                    if ch['kind']=='dynamic':
                        next_items=panels(ch,b)
                        self.play(*[m.Transform(o,n) for o,n in zip(drawn,next_items)],run_time=1.2)
                        spent+=1.2
                        self.wait(1.4);spent+=1.4
                elif physical_key(ch,ch['beats'][k-1])!=physical_key(ch,b):
                    samples=stages(ch,ch['beats'][k-1],b,k)
                    for sample in samples:
                        next_items=panels(ch,sample)
                        assert len(drawn)==len(next_items)
                        # The strain sweep is one gradual movement, whereas
                        # bisection and phi are separate decisions to inspect.
                        duration=.65 if ch['kind']=='deduction' else TRANSITION
                        hold=.20 if ch['kind']=='deduction' else STEP_HOLD
                        self.play(*[m.Transform(o,n) for o,n in zip(drawn,next_items)],run_time=duration)
                        self.wait(hold);spent+=duration+hold
                targets=equations(ch,b)
                keep=0
                if len(previous)==len(b['eq']) or ch['kind'] in ('deduction','phi'):
                    while keep<min(len(previous),len(b['eq'])) and previous[keep]==b['eq'][keep] and keep!=len(previous)-1 and keep!=len(b['eq'])-1:
                        keep+=1
                if shown[keep:]:
                    self.play(*[m.FadeOut(o) for o in shown[keep:]],run_time=.45);spent+=.45
                shown=shown[:keep]
                for o in targets[keep:]:
                    self.play(m.Write(o),run_time=WRITE);spent+=WRITE;shown.append(o)
                    self.wait(READ);spent+=READ
                previous=b['eq']
                end=k==len(ch['beats'])-1
                rest=clock[i][k]-spent-(OUTRO if end else 0.)
                assert rest>=MIN_HOLD-1e-6,(i,k,rest)
                print(f'PACE chapter={i+1} beat={k+1} animation={spent:.2f}s read_hold={rest:.2f}s',flush=True)
                self.wait(rest)
                if end:
                    self.play(*[m.FadeOut(o) for o in [frame]+drawn+shown],run_time=OUTRO)
