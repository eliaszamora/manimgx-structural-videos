"""Spanish Kokoro narration; no truncation or speed changes."""
import json,math
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro import KPipeline
out=Path('flexure_design_build');out.mkdir(exist_ok=True)
story=json.loads(Path('flexure_design/story.json').read_text())
pipe=KPipeline(lang_code='e');clock=[];slots=[];sr=24000
for ch in story:
    durations=[]
    for b in ch['beats']:
        chunks=[np.asarray(a,dtype=np.float32) for _,_,a in pipe(b['n'],voice='em_alex',speed=.98)]
        assert chunks and sum(map(len,chunks))
        audio=np.concatenate(chunks)
        lead=.65
        minimum=2.4+.45+len(b['eq'])*1.45+.8+2.75+.2
        duration=math.ceil(max(minimum,lead+len(audio)/sr+2.3)*60)/60
        slot=np.zeros(round(duration*sr),dtype=np.float32)
        start=round(lead*sr);slot[start:start+len(audio)]=audio
        durations.append(duration);slots.append(slot)
    clock.append(durations)
sf.write(out/'voice.wav',np.concatenate(slots),sr)
(out/'clock.json').write_text(json.dumps(clock))
print('Narration seconds',sum(map(sum,clock)))
