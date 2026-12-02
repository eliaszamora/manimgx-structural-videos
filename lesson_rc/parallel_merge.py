"""Join validated chapter streams without re-encoding video or adding AAC priming between chapters."""
from pathlib import Path
import json, subprocess, wave, shutil
from PIL import Image, ImageDraw
STORY=json.loads(Path('lesson_rc/story.json').read_text())
parts=Path('rc_parts');out=Path('build_rc_parallel');out.mkdir(exist_ok=True)
reports=[];files=[];clock=[];frames=[]
for idx,(ident,heading,kind,steps) in enumerate(STORY):
    p=parts/ident; report=json.loads((p/'report.json').read_text());assert report['id']==ident
    reports.append(report);files.append(p/'video.mp4')
    durations=json.loads((p/'clock.json').read_text())[idx];assert len(durations)==len(steps)
    clock.append(durations)
    for j in range(len(steps)):
        frames.append((p/f'mobile_{j+1:02d}.jpg',f'{ident}.{j+1:02d}'))
assert len({(r['quality'],r['fps']) for r in reports})==1
total=sum(map(sum,clock))
manifest=out/'concat.txt';manifest.write_text(''.join("file '"+str(p.resolve())+"'\n" for p in files))
with wave.open(str(out/'narracion.wav'),'wb') as dst:
    dst.setnchannels(1);dst.setsampwidth(2);dst.setframerate(24000)
    for ident,*_ in STORY:
        with wave.open(str(parts/ident/'voice.wav'),'rb') as src:
            assert (src.getnchannels(),src.getsampwidth(),src.getframerate())==(1,2,24000)
            dst.writeframes(src.readframes(src.getnframes()))
final=out/'doble_armada_CANDIDATO.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(manifest),'-i',str(out/'narracion.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-af','highpass=f=65,loudnorm=I=-18:TP=-2:LRA=9','-movflags','+faststart',str(final)],check=True)
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(final)],text=True))
v=next(s for s in info['streams'] if s['codec_type']=='video');a=next(s for s in info['streams'] if s['codec_type']=='audio')
assert abs(float(v['duration'])-total)<.5 and abs(float(a['duration'])-total)<.5
for start in range(0,len(frames),12):
    sheet=Image.new('RGB',(1200,1000),'#081321');draw=ImageDraw.Draw(sheet)
    for i,(path,label) in enumerate(frames[start:start+12]):
        x=(i%3)*400;y=(i//3)*250
        with Image.open(path) as im:sheet.paste(im,(x+5,y+5))
        draw.text((x+8,y+226),label,fill='white')
    sheet.save(out/f'contact_{start//12+1:02d}.jpg')
(out/'report.json').write_text(json.dumps({'duration':total,'chapters':reports,'video':{k:v[k] for k in ['width','height','avg_frame_rate']},'baseline_wall_seconds':767,'baseline_native_render_seconds':337.2,'status':'CANDIDATE_REQUIRES_HUMAN_REVIEW'},indent=2))
(out/'clock.json').write_text(json.dumps(clock))
print(final, total,flush=True)
