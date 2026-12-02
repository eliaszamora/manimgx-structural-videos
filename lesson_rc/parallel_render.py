"""Render selected chapters independently. Cache only validated results."""
import argparse, hashlib, json, os, shutil, subprocess, time
from pathlib import Path
from PIL import Image, ImageStat
from importlib.metadata import version
ROOT=Path.cwd()
STORY=json.loads(Path('lesson_rc/story.json').read_text())
def run(*args,**kwargs):subprocess.run([str(x) for x in args],check=True,**kwargs)
def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)],text=True))
def check_video(path,w,h,fps,dur):
    info=probe(path); v=next(s for s in info['streams'] if s['codec_type']=='video')
    assert (v['width'],v['height'])==(w,h),v
    f,g=map(int,v['r_frame_rate'].split('/'));assert g and abs(f/g-fps)<.01,v
    assert abs(float(v.get('duration',info['format']['duration']))-dur)<.15,(path,dur,v.get('duration'))
def main():
    p=argparse.ArgumentParser();p.add_argument('--shard',type=int,required=True);p.add_argument('--count',type=int,default=4);p.add_argument('--quality',choices=['draft','review','final'],default='final');a=p.parse_args()
    w,h,fps={'draft':(854,480,15),'review':(1280,720,30),'final':(1920,1080,60)}[a.quality]
    cache=Path('rc_cache/video');cache.mkdir(parents=True,exist_ok=True)
    for idx,(ident,heading,kind,steps) in enumerate(STORY):
        if idx%a.count!=a.shard:continue
        start=time.monotonic();part=Path('rc_parts')/ident; clock=json.loads((part/'clock.json').read_text());dur=sum(clock[idx])
        key=hashlib.sha256()
        for file in ('scene.py','model.py','parallel_render.py','derivations.json'):key.update((Path('lesson_rc')/file).read_bytes())
        key.update(json.dumps([ident,heading,kind,steps,len(STORY),w,h,fps,version('manimgx'),(part/'voice_key.txt').read_text()],ensure_ascii=False).encode())
        cached=cache/(key.hexdigest()+'.mp4');video=part/'video.mp4';hit=cached.exists()
        if hit:
            check_video(cached,w,h,fps,dur);shutil.copy2(cached,video)
        else:
            native=Path('lesson_rc/DobleArmada.mp4')
            native.unlink(missing_ok=True)
            env=dict(os.environ,RC_CHAPTER=ident,RC_CLOCK=str((part/'clock.json').resolve()))
            with (part/'render.log').open('w') as log:
                run('manimgx','render','lesson_rc/scene.py','-r',f'{w}x{h}','--fps',fps,'--crf','19',env=env,stdout=log,stderr=subprocess.STDOUT)
            if not native.is_file():raise RuntimeError('Expected ManimGX output not found')
            v=next(s for s in probe(native)['streams'] if s['codec_type']=='video')
            assert (v['width'],v['height'])==(w,h)
            # Match the proven single-render pipeline's end-padding; chapter duration is the real voice clock.
            run('ffmpeg','-v','error','-y','-i',native,'-vf','tpad=stop_mode=clone:stop_duration=3,format=yuv420p','-an','-c:v','libx264','-preset','veryfast','-crf','19','-r',fps,'-t',f'{dur:.6f}',video)
            check_video(video,w,h,fps,dur);shutil.copy2(video,cached);native.unlink()
        t=0
        for j,d in enumerate(clock[idx]):
            frame=part/f'beat_{j+1:02d}.jpg'
            run('ffmpeg','-v','error','-y','-ss',str(t+min(d-.6,max(3,d*.55))),'-i',video,'-frames:v','1','-vf','scale=640:-2',frame)
            with Image.open(frame) as im:
                assert ImageStat.Stat(im.convert('L')).stddev[0]>3
                im.resize((390,round(390*h/w))).save(part/f'mobile_{j+1:02d}.jpg')
            t+=d
        (part/'report.json').write_text(json.dumps({'id':ident,'duration':dur,'quality':a.quality,'fps':fps,'video_cache_hit':hit,'wall_seconds':time.monotonic()-start,'status':'CANDIDATE_REQUIRES_HUMAN_REVIEW'},indent=2))
        print('Chapter',ident,'cache hit',hit,'seconds',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':main()
