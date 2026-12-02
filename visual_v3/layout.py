"""Reusable composition primitives: scene units on native 16:9 ManimGX canvas."""
from dataclasses import dataclass
import manimgx as m
BG='#101925'; WHITE='#F0F4F8'; MUT='#B2C0CF'; GRID='#405269'
RED='#FFAB91'; BLUE='#91C7FF'; GOLD='#F5D080'; TEAL='#60D4C0'
def text(s,x=0,y=0,size=28,color=WHITE):
    return m.Text(str(s),font_size=size,font='Noto Sans',color=color).move_to([x,y,0])
def math(s,x=0,y=0,size=36,color=WHITE):
    return m.MathTex(s,font_size=size,color=color).move_to([x,y,0])
def line(x,y,X,Y,col=GRID,w=2):
    return m.Line([x,y,0],[X,Y,0],color=col,stroke_width=w)
def group(*items):return m.VGroup(*items)
def dot(x,y,color,r=.075):return m.Dot(point=[x,y,0],radius=r,color=color)
def polygon(points,color,opacity=.2):
    return m.Polygon(*[[x,y,0] for x,y in points],color=color,fill_color=color,fill_opacity=opacity,stroke_width=1.5)
def arrow(x,y,X,Y,col=WHITE):
    if abs(X-x)+abs(Y-y)<.015:return dot(x,y,col,.045)
    return m.Arrow([x,y,0],[X,Y,0],buff=0,color=col,stroke_width=4)
@dataclass(frozen=True)
class Box:
    x:float
    y:float
    w:float
    h:float
    def fit(self,obj,minimum=.65):
        scale=min(1.,self.w/max(obj.width,1e-8),self.h/max(obj.height,1e-8))
        if scale<minimum:raise ValueError(f'Layout requires excessive shrinking: {scale:.3f} in {self}')
        if scale<1:obj.scale(scale)
        obj.move_to([self.x,self.y,0])
        assert obj.width<=self.w+1e-6 and obj.height<=self.h+1e-6
        return obj
    def intersects(self,other):
        return abs(self.x-other.x)<(self.w+other.w)/2-1e-6 and abs(self.y-other.y)<(self.h+other.h)/2-1e-6

# Composition changes with teaching purpose; all boxes exclude title and footer.
TEMPLATES={
    'deduction': {'visual':Box(-3.3,.05,6.7,4.75),'equations':Box(3.45,.05,5.9,4.75)},
    'dynamic': {'visual':Box(-3.90,.45,5.55,3.9),'plot':Box(2.98,.45,6.75,3.9),'equations':Box(0,-2.30,12.8,1.10)},
    'phi': {'visual':Box(-3.10,.05,7.0,4.75),'equations':Box(3.53,.05,5.65,4.75)},
    'related': {'visual':Box(0,.55,12.8,3.75),'equations':Box(0,-2.12,12.8,1.38)},
    'comparison': {'left':Box(-3.4,.0,6.2,4.8),'right':Box(3.4,.0,6.2,4.8)},
    'conceptual': {'visual':Box(0,.3,12.8,4.1),'equations':Box(0,-2.3,12.8,.95)},
    'numeric': {'visual':Box(-4.3,.0,4.4,4.8),'equations':Box(2.3,.0,8.1,4.8)},
}
def validate_templates():
    for name,boxes in TEMPLATES.items():
        for key,b in boxes.items():
            assert abs(b.x)+b.w/2<=6.7 and b.y+b.h/2<=2.5 and b.y-b.h/2>=-2.9,(name,key,b)
        for i,a in enumerate(boxes.values()):
            for b in list(boxes.values())[i+1:]:
                assert not a.intersects(b),(name,a,b)
def chrome(section,title,footer):
    return group(text(section,0,3.66,21,MUT),Box(0,3.13,13.1,.64).fit(text(title,size=34)),
                 line(-6.55,2.65,6.55,2.65),line(-6.55,-3.02,6.55,-3.02),
                 Box(0,-3.42,13.0,.58).fit(text(footer,size=23,color=MUT)))
def semantic_moment():
    """Separate glyph groups: colors carry the same meanings as the force diagram."""
    parts=[math('M_n=',size=39,color=WHITE),math('C_c',size=39,color=RED),
           math('z_c',size=39,color=RED),math('+',size=39,color=WHITE),
           math("C'_s",size=39,color=GOLD),math('z_s',size=39,color=GOLD)]
    xpos=0.
    for o in parts:
        o.move_to([xpos+o.width/2,0,0]);xpos+=o.width+.09
    return group(*parts)

def board_rows(eqs,box,columns=1,slots=None,colors=None):
    """Stable rows, no oversized single line. Each equation has its own bounded cell.
    Rows can be split into two columns for wider, shorter numeric compositions.
    """
    from math import ceil
    n=ceil((slots or len(eqs))/columns); rows=[]
    row_h=min(.87,box.h/max(n,1))
    for i,s in enumerate(eqs):
        col=i//n; j=i%n; cw=box.w/columns
        cell=Box(box.x-box.w/2+cw*(col+.5),box.y+box.h/2-row_h*(j+.5),cw-.16,row_h-.11)
        f=semantic_moment() if s=="M_n=C_cz_c+C'_sz_s" else math(s,size=39,color=colors[i] if colors else (GOLD if i==len(eqs)-1 else WHITE))
        cell.fit(f,minimum=.46)
        # Align at left within each column, keeping consistent row baselines.
        f.move_to([cell.x-cell.w/2+f.width/2,cell.y,0])
        rows.append(f)
    return rows
