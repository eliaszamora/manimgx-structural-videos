"""Produce visual evidence at full review resolution and mobile scale."""
import json,subprocess,sys,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageStat
out=Path('cordova_build');mode=sys.argv[1]
from model import verify
verify();story=json.loads(Path('cordova_413_414/story.json').read_text())
def run(*args):subprocess.run([str(x) for x in args],check=True)
def info(p):return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)],text=True))
def frame(p,t,name,strict=True):
    dest=out/name
    run('ffmpeg','-v','error','-y','-ss',f'{t:.4f}','-i',p,'-frames:v','1',dest)
    with Image.open(dest) as im:
        assert im.size==((1280,720) if mode=='preview' else (1920,1080))
        sd=ImageStat.Stat(im.convert('L')).stddev[0]
        print(f'{name} t={t:.4f}s contrast={sd:.3f}',flush=True)
        if strict:assert sd>3,(name,t,sd)
    return dest
def sheet(paths,name):
    w,h=390,219; result=Image.new('RGB',(3*400,((len(paths)+2)//3)*250),'#101925');draw=ImageDraw.Draw(result)
    for i,p in enumerate(paths):
        x=(i%3)*400+5;y=(i//3)*250+5
        with Image.open(p) as im:result.paste(im.resize((w,h)),(x,y))
        draw.text((x,y+h+5),p.stem,fill='white')
    result.save(out/name,quality=92)
beats=sum(len(ch['beats']) for ch in story)
if mode=='preview':
    p=out/'preview.mp4';d=float(info(p)['format']['duration'])
    # Serial preview: 0.2 s per object in/out, 0.6 s at full composition.
    schedule=[];t=0.
    for ch in story:
        for b in ch['beats']:
            n=2+len(b['eq']);schedule.append(t+.2*n+.3);t+=.4*n+.6
    assert abs(d-t)<.25,(d,t)
    paths=[frame(p,s,f'preview_{i+1:02d}.jpg',strict=False) for i,s in enumerate(schedule)]
    sheet(paths,'preview_contact.jpg')
    invalid=[]
    for path in paths:
        with Image.open(path) as im:
            sd=ImageStat.Stat(im.convert('L')).stddev[0]
            if sd<=3:invalid.append((path.name,sd))
    preview_log=(out/'preview.log').read_text()
    warnings=[int(n) for n in re.findall(r'layout:\s*(\d+)\s+problems?',preview_log)]
    (out/'preview_check.json').write_text(json.dumps({'frames':len(paths),'low_contrast':invalid,'layout_warning_counts':warnings,'note':'No positive count does not substitute visual review'},indent=2))
    assert not invalid,invalid
    assert not any(warnings),('Preview layout gate: fix reported issues before narrated render',warnings)
elif mode=='pilot':
    clock=json.loads((out/'clock.json').read_text())
    dur=sum(map(sum,clock));native=out/'native.mp4'
    raw=info(native);assert abs(float(raw['format']['duration'])-dur)<2.
    p=out/'cordova_413_414_CANDIDATO.mp4'
    run('ffmpeg','-v','error','-y','-i',native,'-i',out/'voice.wav','-vf','tpad=stop_mode=clone:stop_duration=2,format=yuv420p','-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast','-crf','19','-r','60','-c:a','aac','-b:a','192k','-ar','48000','-af','highpass=f=65,loudnorm=I=-18:TP=-2:LRA=9','-t',f'{dur:.6f}','-movflags','+faststart',p)
    data=info(p);v=next(s for s in data['streams'] if s['codec_type']=='video');a=next(s for s in data['streams'] if s['codec_type']=='audio')
    assert (v['width'],v['height'])==(1920,1080)
    assert v['r_frame_rate']=='60/1'
    assert all(abs(float(s['duration'])-dur)<.3 for s in (v,a))
    log=(out/'render.log').read_text()
    paths=[];t=0.
    for i,ch in enumerate(clock):
        for j,d in enumerate(ch):
            paths.append(frame(p,t+d*.75,f'pilot_{i+1:02d}_{j+1:02d}.jpg'));t+=d
    sheet(paths,'pilot_contact.jpg')
    warnings=re.findall(r'layout:\s*(\d+)\s+problems?',log)
    pace=re.findall(r'PACE chapter=(\d+) beat=(\d+) animation=([\d.]+)s read_hold=([\d.]+)s',log)
    assert len(pace)==beats,(len(pace),beats)
    assert min(float(p[3]) for p in pace)>=2.74
    motion=[];t=0.
    for i,ch in enumerate(clock):
        for j,d in enumerate(ch):
            # Two earlier samples per beat, in addition to the final composition.
            for f in (.25,.5):
                motion.append(frame(p,t+d*f,f'motion_{i+1:02d}_{j+1:02d}_{int(f*100):02d}.jpg'))
            t+=d
    sheet(motion,'motion_contact.jpg')
    assert not any(int(n) for n in warnings),('Narrated render has layout warnings',warnings)
    (out/'pacing_report.json').write_text(json.dumps({'layout_warning_count':int(warnings[-1]) if warnings else None,'timings':[{'chapter':int(x[0]),'beat':int(x[1]),'animation_seconds':float(x[2]),'final_hold_seconds':float(x[3])} for x in pace]},indent=2))
    (out/'report.json').write_text(json.dumps({'status':'CANDIDATE_REQUIRES_VISUAL_AND_AUDIO_REVIEW','duration':dur,'resolution':[1920,1080],'fps':60,'beats':beats,'video':{'codec':v['codec_name'],'duration':v['duration']},'audio':{'codec':a['codec_name'],'duration':a['duration']},'frames':[p.name for p in paths]},indent=2))
    print(f'Pilot: {dur:.2f}s, {beats} representative frames, 1080p60')
else:raise ValueError(mode)
