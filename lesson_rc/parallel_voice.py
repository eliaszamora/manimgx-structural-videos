"""Cache neural audio independently of changes to the graphics."""
import argparse, hashlib, json, math, os
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro import KPipeline
from importlib.metadata import version
STORY=json.loads(Path('lesson_rc/story.json').read_text())
def main():
    p=argparse.ArgumentParser();p.add_argument('--shard',type=int,required=True);p.add_argument('--count',type=int,default=4);p.add_argument('--fps',type=int,default=60);a=p.parse_args()
    assert 0<=a.shard<a.count
    base=Path('rc_cache/audio');base.mkdir(parents=True,exist_ok=True)
    out=Path('rc_parts');out.mkdir(exist_ok=True);pipe=None
    for idx,(ident,heading,kind,steps) in enumerate(STORY):
        if idx%a.count!=a.shard:continue
        key=hashlib.sha256(json.dumps([ident,[n for n,_ in steps],a.fps,version('kokoro'),'em_alex',.98,'timing-v1'],ensure_ascii=False).encode()).hexdigest()
        wav=base/(key+'.wav');meta=base/(key+'.json')
        if wav.exists() and meta.exists():
            durations=json.loads(meta.read_text())
            if len(durations)!=len(steps) or abs(sf.info(wav).duration-sum(durations))>.01:raise ValueError('Invalid audio cache')
            print('Audio cache hit',ident,flush=True)
        else:
            if pipe is None:pipe=KPipeline(lang_code='e')
            durations=[];slots=[]
            for narration,_ in steps:
                parts=[np.asarray(x,dtype=np.float32) for _,_,x in pipe(narration,voice='em_alex',speed=.98)]
                if not parts or not sum(map(len,parts)):raise RuntimeError('Empty Kokoro narration')
                audio=np.concatenate(parts);duration=max(5,math.ceil((len(audio)/24000+1.2)*a.fps)/a.fps)
                slot=np.zeros(round(duration*24000),dtype=np.float32);start=10800;slot[start:start+len(audio)]=audio
                durations.append(duration);slots.append(slot)
            sf.write(wav,np.concatenate(slots),24000);meta.write_text(json.dumps(durations))
            print('Generated audio',ident,flush=True)
        chapter=out/ident;chapter.mkdir(exist_ok=True)
        import shutil
        shutil.copy2(wav,chapter/'voice.wav')
        clock=[[] for _ in STORY];clock[idx]=durations
        (chapter/'clock.json').write_text(json.dumps(clock))
        (chapter/'voice_key.txt').write_text(key)
if __name__=='__main__':main()
