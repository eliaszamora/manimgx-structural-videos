"""One isolated native-render process per probe. No audio, no replacement renderer."""
import importlib.util,json,os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'visual_v3'))
from layout import *
def module(name,folder):
    loc=ROOT/folder/'scene.py'
    sys.path.insert(0,str(loc.parent))
    spec=importlib.util.spec_from_file_location(name,loc)
    obj=importlib.util.module_from_spec(spec);sys.modules[name]=obj
    spec.loader.exec_module(obj)
    return obj

def beat(lesson,i,j,part):
    ch=lesson.STORY[i];b=ch['beats'][j]
    if part=='panel':return [lesson.panel(ch,b)]
    if part=='equations':return lesson.equations(ch,b)
    return [chrome(ch['section'],ch['title'],ch['footer']),lesson.panel(ch,b)]+lesson.equations(ch,b)

class GXProbe(m.Scene):
    def show(self,items,mode='fade'):
        if mode=='add':
            self.add(*items);self.wait(1.0);return
        if mode=='serial':
            for o in items:self.play(m.FadeIn(o),run_time=.20)
            self.wait(.40)
            for o in items:self.play(m.FadeOut(o),run_time=.20)
            return
        self.play(*[m.FadeIn(o) for o in items],run_time=.20)
        self.wait(.40)
        self.play(*[m.FadeOut(o) for o in items],run_time=.20)
    def construct(self):
        self.camera.background_color=BG
        p=json.loads(os.environ['GX_PROBE'])
        mode=p['mode']
        print('PROBE START',p,flush=True)
        if mode=='primitives':
            self.show([m.Rectangle(width=1.4,height=2,stroke_color=TEAL).move_to([-2,0,0]),dot(-2,0,BLUE),line(-.8,-1,.8,1,RED),text('ManimGX',2,0)])
        elif mode=='math':
            self.show([math(r'\varepsilon=0.003(d/c-1)',0,.8,34),math(r'\phi M_n',0,-.8,34)])
        elif mode=='nested':
            self.show([group(group(text('A',-2,1),dot(-2,0,BLUE)),group(math('A_s',1,1),line(0,-1,2,-1,TEAL)))])
        elif mode=='duplicate':
            def make():
                return [group(text('A',-1,1),text('A',1,1),math('c',-1,-1),math('c',1,-1))]
            self.show(make());self.show(make())
        elif mode=='discard':
            for _ in range(5):
                group(math('c'),text('A'))
            self.show([group(math('c',-1,0),text('A',1,0))])
        elif mode=='baseline':
            lesson=module('gx_baseline','flexure_design')
            self.show(beat(lesson,0,0,'all'))
        else:
            lesson=module('gx_cordova','cordova_413_414')
            if p.get('variant'):
                lesson.STORY[14]['beats'][0]['eq']=p['variant']
            if p.get('preflight'):
                print('PROBE PREFLIGHT START',flush=True);lesson.preflight()
                print('PROBE PREFLIGHT END',flush=True)
            for i,j in p.get('beats',[[0,0]]):
                print(f'PROBE BEAT {i+1}/{j+1} part={p.get("part","all")}',flush=True)
                items=beat(lesson,i,j,p.get('part','all'))
                if 'row' in p:items=[items[p['row']]]
                print('PROBE BUILT',flush=True)
                self.show(items,mode if mode in ('add','serial') else 'fade')
                print('PROBE SHOWN',flush=True)
        print('PROBE COMPLETE',flush=True)
