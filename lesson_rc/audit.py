from pathlib import Path
import json, subprocess, math
from PIL import Image,ImageOps,ImageDraw,ImageStat
B=Path('build_rc'); out=B/'qa';out.mkdir(exist_ok=True)
video=B/'doble_armada_CANDIDATO.mp4'
clock=json.loads((B/'clock.json').read_text())
def run(*a):subprocess.run(a,check=True)
data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)],text=True))
v=next(s for s in data['streams'] if s['codec_type']=='video')
a=next(s for s in data['streams'] if s['codec_type']=='audio')
duration=sum(map(sum,clock))
assert (v['width'],v['height'])==(1920,1080)
assert abs(float(v['duration'])-duration)<.5 and abs(float(a['duration'])-duration)<.5
t=0; frames=[]; report=[]
for i,steps in enumerate(clock):
    for j,dur in enumerate(steps):
        when=t+min(dur-.6,max(3,dur*.55))
        path=out/f'chapter_{i+1:02d}_beat_{j+1:02d}.jpg'
        run('ffmpeg','-v','error','-y','-ss',str(when),'-i',str(video),'-frames:v','1','-vf','scale=640:-2',str(path))
        im=Image.open(path).convert('RGB')
        assert ImageStat.Stat(im.convert('L')).stddev[0]>3, f'Blank {path}'
        small=ImageOps.contain(im,(390,220));small.save(out/f'mobile_{i+1:02d}_{j+1:02d}.jpg')
        frames.append((small.copy(),f'{i+1:02d}.{j+1:02d}   {when:.1f}s'))
        report.append({'chapter':i+1,'beat':j+1,'time':when})
        t+=dur
for start in range(0,len(frames),16):
    page=Image.new('RGB',(4*400,4*250),'#081321');draw=ImageDraw.Draw(page)
    for i,(im,label) in enumerate(frames[start:start+16]):
        x=(i%4)*400;y=(i//4)*250;page.paste(im,(x+5,y+5));draw.text((x+8,y+226),label,fill='white')
    page.save(out/f'contact_{start//16+1:02d}.jpg')
(out/'report.json').write_text(json.dumps({'duration':duration,'video':{k:v[k] for k in ['width','height','r_frame_rate','avg_frame_rate']},'frames':report,'status':'CANDIDATE_REQUIRES_HUMAN_REVIEW'},indent=2))
