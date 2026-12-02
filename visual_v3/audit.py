"""Produce visual evidence at full review resolution and mobile scale."""
import json,subprocess,sys,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageStat
out=Path('visual_v3_build');mode=sys.argv[1]
from states import load_story,verify_states
story=load_story();verify_states()
def run(*args):subprocess.run([str(x) for x in args],check=True)
def info(p):return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)],text=True))
def frame(p,t,name,strict=True):
    dest=out/name
    run('ffmpeg','-v','error','-y','-ss',f'{t:.4f}','-i',p,'-frames:v','1',dest)
    with Image.open(dest) as im:
        assert im.size==(1280,720)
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
    p=out/'preview.mp4';d=float(info(p)['format']['duration']);assert abs(d-beats)<.2,(d,beats)
    paths=[frame(p,i+.5,f'preview_{i+1:02d}.jpg',strict=False) for i in range(beats)]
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
    p=out/'visual_v3_PILOTO.mp4'
    run('ffmpeg','-v','error','-y','-i',native,'-i',out/'voice.wav','-vf','tpad=stop_mode=clone:stop_duration=2,format=yuv420p','-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-af','highpass=f=65,loudnorm=I=-18:TP=-2:LRA=9','-t',f'{dur:.6f}','-movflags','+faststart',p)
    data=info(p);v=next(s for s in data['streams'] if s['codec_type']=='video');a=next(s for s in data['streams'] if s['codec_type']=='audio')
    assert (v['width'],v['height'])==(1280,720)
    assert v['r_frame_rate']=='30/1'
    assert all(abs(float(s['duration'])-dur)<.3 for s in (v,a))
    log=(out/'render.log').read_text()
    events=[json.loads(line[6:]) for line in log.splitlines() if line.startswith('STATE ')]
    expected=[(i+1,j+1,b) for i,ch in enumerate(story) if ch['kind']=='dynamic' for j,b in enumerate(ch['beats'])]
    assert len(events)==len(expected),(len(events),len(expected))
    for e,(i,j,b) in zip(events,expected):
        assert (e['chapter'],e['beat'])==(i,j)
        for key in ('c','lo','hi','phase','iteration','eq'):
            assert e[key]==b[key],(key,e,b)
    stable_frames=[];transition_frames=[];offset=0.
    emap={(e['chapter'],e['beat']):e for e in events}
    for i,ch in enumerate(clock,1):
        for j,d in enumerate(ch,1):
            if (i,j) in emap:
                e=emap[i,j];t=offset+e['stable_after']+.4
                assert t<offset+d
                name=f'state_{i:02d}_{j:02d}.jpg'
                frame(p,t,name);stable_frames.append(dict(e,timestamp=t,frame=name))
                if j>1:
                    for label,dt in [('before',-.15),('during',.85),('after',e['stable_after']+.2)]:
                        dest=f'transition_{i:02d}_{j:02d}_{label}.jpg'
                        frame(p,offset+dt,dest);transition_frames.append({'chapter':i,'beat':j,'phase':label,'timestamp':offset+dt,'frame':dest})
            offset+=d
    (out/'state_report.json').write_text(json.dumps({'status':'STATE_TRACE_VERIFIED_VISUAL_REVIEW_REQUIRED','states':stable_frames,'transitions':transition_frames},indent=2))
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
    (out/'pacing_report.json').write_text(json.dumps({'layout_warning_count':int(warnings[-1]) if warnings else None,'timings':[{'chapter':int(x[0]),'beat':int(x[1]),'animation_seconds':float(x[2]),'final_hold_seconds':float(x[3])} for x in pace]},indent=2))
    (out/'report.json').write_text(json.dumps({'status':'CANDIDATE_REQUIRES_VISUAL_AND_AUDIO_REVIEW','duration':dur,'resolution':[1280,720],'fps':30,'beats':beats,'video':{'codec':v['codec_name'],'duration':v['duration']},'audio':{'codec':a['codec_name'],'duration':a['duration']},'frames':[p.name for p in paths]},indent=2))
    print(f'Pilot: {dur:.2f}s, {beats} representative frames, 720p30')
else:raise ValueError(mode)
