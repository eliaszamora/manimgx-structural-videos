"""Kokoro natural: el reloj lo determina cada fragmento hablado, sin recortes."""
from pathlib import Path
import json, math, numpy as np, soundfile as sf
from kokoro import KPipeline
base=Path(__file__).parent
beats=json.loads((base/'story.json').read_text())
build=Path('build_rc'); build.mkdir(exist_ok=True)
pipe=KPipeline(lang_code='e')
sr=24000; segments=[]; clock=[]
for ident,heading,kind,steps in beats:
    slots=[]
    for narration,formula in steps:
        chunks=[np.asarray(a,dtype=np.float32) for _,_,a in pipe(narration,voice='em_alex',speed=.98)]
        if not chunks or not sum(map(len,chunks)): raise RuntimeError('Sin voz Kokoro')
        audio=np.concatenate(chunks)
        dur=max(5,math.ceil((len(audio)/sr+1.2)*60)/60)
        slot=np.zeros(round(dur*sr),dtype=np.float32)
        start=int(.45*sr); slot[start:start+len(audio)]=audio
        segments.append(slot);slots.append(dur)
    clock.append(slots)
    print(ident,slots,flush=True)
sf.write(build/'narracion.wav',np.concatenate(segments),sr)
(build/'clock.json').write_text(json.dumps(clock))
