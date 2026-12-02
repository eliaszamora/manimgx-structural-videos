"""Kokoro em_alex, per-beat timing quantized to 30 fps."""
import json,math
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro import KPipeline
from pacing import minimum_slot
root=Path('visual_v3');out=Path('visual_v3_build');out.mkdir(exist_ok=True)
story=json.loads((root/'pilot_story.json').read_text())
pipe=KPipeline(lang_code='e');clock=[];slots=[];sr=24000
for ch in story:
    durations=[]
    for k,beat in enumerate(ch['beats']):
        chunks=[np.asarray(a,dtype=np.float32) for _,_,a in pipe(beat['n'],voice='em_alex',speed=.98)]
        if not chunks or not sum(map(len,chunks)):raise RuntimeError('No Kokoro audio')
        audio=np.concatenate(chunks)
        duration=math.ceil(max(minimum_slot(ch,k),len(audio)/sr+2.5)*30)/30
        slot=np.zeros(round(duration*sr),dtype=np.float32);slot[10800:10800+len(audio)]=audio
        durations.append(duration);slots.append(slot)
    clock.append(durations)
sf.write(out/'voice.wav',np.concatenate(slots),sr)
(out/'clock.json').write_text(json.dumps(clock))
print('Narration seconds',sum(map(sum,clock)))
