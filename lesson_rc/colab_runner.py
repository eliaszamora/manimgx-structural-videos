"""Colab production runner. No credentials, remote servers or Drive mounts.
Run only from an explicitly reviewed, pinned revision.
"""
import argparse, hashlib, importlib.metadata as md, json, math, os, shutil, subprocess, sys, time
from pathlib import Path
import numpy as np
import soundfile as sf
import torch
from PIL import Image, ImageStat
from kokoro import KPipeline
ROOT=Path(__file__).resolve().parents[1]
STORY=json.loads((ROOT/'lesson_rc/story.json').read_text())
SR=24000
def run(args, **kw):
    subprocess.run([str(x) for x in args],check=True,cwd=ROOT,**kw)
def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)],text=True))
def validate(path,w,h,fps,dur):
    p=probe(path); v=next(s for s in p['streams'] if s['codec_type']=='video'); a=next(s for s in p['streams'] if s['codec_type']=='audio')
    assert (v['width'],v['height'])==(w,h),v
    f,g=map(int,v['r_frame_rate'].split('/')); assert g and abs(f/g-fps)<.01,v
    for stream in (v,a): assert abs(float(stream['duration'])-dur)<.5,stream
    return p
def digest(ident,steps,w,h,fps,device,renderer):
    z=hashlib.sha256()
    for p in ['scene.py','model.py','colab_runner.py']:
        z.update((ROOT/'lesson_rc'/p).read_bytes())
    z.update(json.dumps([ident,steps,w,h,fps,device,md.version('kokoro'),renderer,'em_alex',.98],ensure_ascii=False).encode())
    return z.hexdigest()[:20]
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--renderer',required=True,type=Path)
    p.add_argument('--quality',choices=['draft','review','final'],default='draft')
    p.add_argument('--chapters',default='01',help='01,02,... or all')
    p.add_argument('--device',choices=['auto','cpu','cuda'],default='auto')
    p.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    w,h,fps={'draft':(854,480,15),'review':(1280,720,30),'final':(1920,1080,60)}[args.quality]
    device=('cuda' if torch.cuda.is_available() else 'cpu') if args.device=='auto' else args.device
    if device=='cuda' and not torch.cuda.is_available(): raise RuntimeError('CUDA requested but unavailable')
    print('Kokoro:',device,torch.cuda.get_device_name(0) if device=='cuda' else '',flush=True)
    renderer=subprocess.check_output([str(args.renderer),'--version'],text=True).strip()
    print('ManimGX:',renderer,flush=True)
    run([sys.executable,ROOT/'lesson_rc/model.py'])
    run([sys.executable,ROOT/'lesson_rc/check.py'])
    wanted=[b[0] for b in STORY] if args.chapters=='all' else args.chapters.split(',')
    assert wanted and len(wanted)==len(set(wanted)) and set(wanted)<=set(b[0] for b in STORY)
    out=args.out.resolve()/args.quality;out.mkdir(parents=True,exist_ok=True)
    pipe=None; completed=[]; total=0
    for index,(ident,heading,kind,steps) in enumerate(STORY):
        if ident not in wanted:continue
        fingerprint=digest(ident,steps,w,h,fps,device,renderer)
        folder=out/f'{ident}_{fingerprint}';folder.mkdir(exist_ok=True)
        final=folder/'chapter.mp4'; meta=folder/'report.json'
        if final.exists() and meta.exists():
            report=json.loads(meta.read_text()); assert report['fingerprint']==fingerprint
            validate(final,w,h,fps,report['duration'])
            print('Cache OK:',ident,flush=True)
        else:
            t0=time.monotonic()
            wav=folder/'voice.wav';clockfile=folder/'clock.json'
            if wav.exists() and clockfile.exists():
                clock=json.loads(clockfile.read_text()); assert len(clock[index])==len(steps)
            else:
                if pipe is None:pipe=KPipeline(lang_code='e',device=device,repo_id='hexgrad/Kokoro-82M')
                clock=[[] for _ in STORY];slots=[]
                for narration,_ in steps:
                    chunks=[a.detach().cpu().numpy().astype(np.float32) if hasattr(a,'detach') else np.asarray(a,dtype=np.float32) for _,_,a in pipe(narration,voice='em_alex',speed=.98)]
                    if not chunks or not sum(map(len,chunks)):raise RuntimeError('Kokoro produced no audio')
                    audio=np.concatenate(chunks)
                    # Whole frames, integer samples at 15/30/60 fps.
                    dur=max(5,math.ceil((len(audio)/SR+1.2)*fps)/fps)
                    slot=np.zeros(round(dur*SR),dtype=np.float32);start=int(.45*SR)
                    slot[start:start+len(audio)]=audio;slots.append(slot);clock[index].append(dur)
                sf.write(wav,np.concatenate(slots),SR)
                clockfile.write_text(json.dumps(clock))
            dur=sum(clock[index])
            assert abs(sf.info(wav).duration-dur)<.01
            native=folder/'native.mp4'
            env=dict(os.environ,RC_CHAPTER=ident,RC_CLOCK=str(clockfile))
            # Explicit output path: no guessing the latest MP4.
            with (folder/'render.log').open('w') as log:
                run([args.renderer,'render',ROOT/'lesson_rc/scene.py','DobleArmada','-o',native,'-r',f'{w}x{h}','--fps',fps,'--preset','fast','--crf','19'],env=env,stdout=log,stderr=subprocess.STDOUT)
            info=probe(native);v=next(s for s in info['streams'] if s['codec_type']=='video')
            assert (v['width'],v['height'])==(w,h)
            assert abs(float(v.get('duration',info['format']['duration']))-dur)<2
            temp=folder/'candidate.tmp.mp4'
            run(['ffmpeg','-v','error','-y','-i',native,'-i',wav,'-vf','tpad=stop_mode=clone:stop_duration=2,format=yuv420p','-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','fast','-crf','19','-r',fps,'-c:a','aac','-b:a','192k','-ar','48000','-af','highpass=f=65,loudnorm=I=-18:TP=-2:LRA=9','-t',f'{dur:.6f}','-movflags','+faststart',temp])
            validate(temp,w,h,fps,dur)
            t=0
            for j,d in enumerate(clock[index]):
                at=t+min(d-.6,max(3,d*.55));frame=folder/f'beat_{j+1:02d}.jpg'
                run(['ffmpeg','-v','error','-y','-ss',str(at),'-i',temp,'-frames:v','1','-vf','scale=640:-2',frame])
                assert ImageStat.Stat(Image.open(frame).convert('L')).stddev[0]>3
                Image.open(frame).resize((390,round(390*h/w))).save(folder/f'mobile_{j+1:02d}.jpg')
                t+=d
            temp.replace(final)
            report={'id':ident,'heading':heading,'fingerprint':fingerprint,'duration':dur,'quality':args.quality,'kokoro_device':device,'renderer':renderer,'wall_seconds':time.monotonic()-t0,'status':'CANDIDATE_REQUIRES_HUMAN_REVIEW'}
            meta.write_text(json.dumps(report,ensure_ascii=False,indent=2))
            print('Completed',ident,report['wall_seconds'],flush=True)
        completed.append(final);total+=report['duration']
        # A manifest updated after every successful chapter; no cloud upload.
        (out/'progress.json').write_text(json.dumps({'chapters':[str(x.relative_to(out)) for x in completed],'duration':total},indent=2))
    if set(wanted)==set(b[0] for b in STORY):
        # Re-encode once to ensure continuous timestamps and consistent A/V across chapter boundaries.
        manifest=out/'concat.txt';manifest.write_text(''.join("file '"+str(x).replace("'","'\\''")+"'\n" for x in completed))
        final=out/'doble_armada_CANDIDATO.mp4'
        run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',manifest,'-c:v','libx264','-preset','fast','-crf','19','-r',fps,'-c:a','aac','-b:a','192k','-movflags','+faststart',final])
        validate(final,w,h,fps,total)
        print(final,flush=True)
    else:print('Partial render only; no full video declared.',flush=True)
if __name__=='__main__':main()
